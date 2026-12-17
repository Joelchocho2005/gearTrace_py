"""ControladorCrearPedidoReposicion: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

import secrets
from datetime import timedelta
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import or_, select

from geartrace.aba.Modelo.LineaPedido import LineaPedido
from geartrace.aba.Modelo.PedidoReposicion import ESTADO_BORRADOR, PedidoReposicion
from geartrace.aba.Modelo.Proveedor import Proveedor
from geartrace.nucleo_comun import configuracion
from geartrace.nucleo_comun.documentos_pdf import generar_pdf, html_documento
from geartrace.seg import permisos

if TYPE_CHECKING:
    from geartrace.aba.Controlador.ControladorConsultarCatalogoProveedor import ControladorConsultarCatalogoProveedor
    from geartrace.inv.Controlador.ControladorConsultarInventario import ControladorConsultarInventario
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol


class ControladorCrearPedidoReposicion:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        consultarCatalogoProveedor: ControladorConsultarCatalogoProveedor | None = None,
        consultarInventario: ControladorConsultarInventario | None = None,
        validarRol: ControladorValidarRol | None = None,
    ) -> None:
        self.proveedor: Proveedor | None = None
        self.pedidoReposicion: PedidoReposicion | None = None
        self.lineaPedido: LineaPedido | None = None
        self.consultarCatalogoProveedor = consultarCatalogoProveedor
        self.consultarInventario = consultarInventario
        self.validarRol = validarRol

    def agregarArticulo(self, datos, sesion):
        """CU-ABA-05 pasos 3-4 (docs/secuencias.md 5-8), con ALT 3.1 y ALT 3.2."""
        self.validarRol.validarRol(datos.usuario, permisos.CREAR_PEDIDO_REPOSICION)
        alerta = _cargar_borrador(self, datos.codigoPedido, sesion)
        if alerta is not None:
            return alerta
        if not self.validarCantidad(datos.txtCantidadSolicitada):  # ALT 3.1: no se agrega
            return _respuesta("mostrarAlertaPedido", self.pedidoReposicion, texto=TEXTO_CANTIDAD_INVALIDA)
        cantidad = int(str(datos.txtCantidadSolicitada).strip())

        catalogo = {a.codigo: a for a in self.consultarCatalogoProveedor.obtenerCatalogo(self.proveedor)}
        articulo = catalogo.get((datos.cmbArticuloCatalogo or "").strip())
        if articulo is None:
            return _respuesta("mostrarAlertaPedido", self.pedidoReposicion, texto=TEXTO_FUERA_DE_CATALOGO)

        aviso = None
        self.lineaPedido = next((l for l in self.pedidoReposicion.lineasPedido
                                 if l.codigoArticulo == articulo.codigo), None)
        if self.lineaPedido is not None:  # ALT 3.2: artículo duplicado, se suma la cantidad
            self.lineaPedido.sumarCantidad(cantidad)
            aviso = TEXTO_CANTIDAD_SUMADA.format(nombre=articulo.nombre)
        else:  # 7. «create» LineaPedido
            self.lineaPedido = LineaPedido(codigoArticulo=articulo.codigo, cantidad=cantidad,
                                           precioUnitario=articulo.precioUnitario,
                                           subtotal=Decimal(cantidad) * Decimal(articulo.precioUnitario))
            self.lineaPedido.articulo = articulo
            self.pedidoReposicion.lineasPedido.append(self.lineaPedido)
        self.pedidoReposicion.calcularTotal()  # 8. calcularTotal()
        sesion.commit()
        # Sin operación de Vista en la secuencia: se vuelve a mostrar el catálogo con las líneas
        return _respuesta("mostrarCatalogo", self.pedidoReposicion,
                          catalogo=[_articulo(a) for a in catalogo.values()], aviso=aviso)

    def confirmarEmitirPedido(self, datos, sesion):
        """CU-ABA-05 pasos 5-7 (docs/secuencias.md 9-15), con EX 5.1 y EX 7.1."""
        self.validarRol.validarRol(datos.usuario, permisos.CREAR_PEDIDO_REPOSICION)
        codigo_borrador = (datos.codigoPedido or "").strip()
        alerta = _cargar_borrador(self, codigo_borrador, sesion)
        if alerta is not None:
            return alerta
        # 11. tieneLineas() → alt [EX 5.1] 12. mostrarAlertaPedido()
        if not self.pedidoReposicion.tieneLineas():
            return _respuesta("mostrarAlertaPedido", self.pedidoReposicion, texto=TEXTO_SIN_LINEAS)
        try:
            self.pedidoReposicion.calcularTotal()
            self.pedidoReposicion.emitir(sesion)   # 13. emitir()
            self.pedidoReposicion.guardar(sesion)  # 14. guardar()
        except Exception:
            # EX 7.1: guardar() ya deshizo; el borrador sigue intacto en la base y se devuelve
            sesion.expunge_all()
            self.pedidoReposicion = sesion.get(PedidoReposicion, codigo_borrador)
            return _respuesta("mostrarAlertaPedido", self.pedidoReposicion, texto=TEXTO_ERROR_GUARDAR)
        # 15. mostrarResumenPedido()
        return _respuesta("mostrarResumenPedido", self.pedidoReposicion,
                          urlPdf=f"/aba/pedidos/{self.pedidoReposicion.codigoPedido}/pdf")

    def seleccionarProveedor(self, datos, sesion):
        """CU-ABA-05 pasos 1-2 (docs/secuencias.md 1-4): crea el borrador y muestra el catálogo."""
        self.validarRol.validarRol(datos.usuario, permisos.CREAR_PEDIDO_REPOSICION)
        self.proveedor = sesion.get(Proveedor, (datos.cmbProveedorDestinatario or "").strip())
        if self.proveedor is None or not self.proveedor.activo:
            return {"vista": "mostrarAlertaPedido", "texto": TEXTO_PROVEEDOR_INVALIDO}
        _borrar_borradores_abandonados(sesion)
        # 3. «create» PedidoReposicion: borrador con código provisional BOR-…; fechaEmision guarda cuándo se
        # creó el borrador hasta que emitir() le pone la fecha de emisión real.
        self.pedidoReposicion = PedidoReposicion(
            codigoPedido=f"BOR-{secrets.token_hex(4).upper()}", ruc=self.proveedor.ruc,
            estado=ESTADO_BORRADOR, total=Decimal("0.00"), fechaEmision=configuracion.ahora())
        sesion.add(self.pedidoReposicion)
        sesion.commit()
        catalogo = self.consultarCatalogoProveedor.obtenerCatalogo(self.proveedor)
        # 4. mostrarCatalogo()
        return _respuesta("mostrarCatalogo", self.pedidoReposicion, catalogo=[_articulo(a) for a in catalogo])

    def generarPdf(self, pedido, datos, sesion):
        """PDF imprimible del pedido emitido (RNF-COM-01: ≤ 3 s, legible sin instalar nada). `pedido` es
        el código o el PedidoReposicion. Devuelve los bytes, o None si no existe o sigue en borrador.
        Operación nueva (cambio D3 del diagrama, PENDIENTES.md)."""
        self.validarRol.validarRol(datos.usuario, permisos.CREAR_PEDIDO_REPOSICION)
        if not isinstance(pedido, PedidoReposicion):
            pedido = sesion.get(PedidoReposicion, (pedido or "").strip())
        if pedido is None or pedido.estado == ESTADO_BORRADOR:
            return None
        self.pedidoReposicion = pedido
        fecha = pedido.fechaEmision.strftime("%d/%m/%Y %H:%M") if pedido.fechaEmision else ""
        html = html_documento(
            titulo=f"Pedido de reposición {pedido.codigoPedido}",
            datos=[("Proveedor", f"{pedido.proveedor.razonSocial} (RUC {pedido.proveedor.ruc})"),
                   ("Fecha de emisión", fecha), ("Estado", pedido.estado or "")],
            columnas=["Código", "Artículo", "Cantidad", "Precio unitario", "Subtotal"],
            filas=[[l.codigoArticulo, l.articulo.nombre if l.articulo else "", str(l.cantidad),
                    f"$ {l.precioUnitario}", f"$ {l.subtotal}"] for l in pedido.lineasPedido],
            total=f"$ {pedido.total}",
        )
        return generar_pdf(html)

    def validarCantidad(self, cantidad):
        """ALT 3.1: True solo si es un entero positivo (rechaza vacío, cero, negativos y decimales)."""
        if isinstance(cantidad, bool) or cantidad is None or isinstance(cantidad, float):
            return False
        if isinstance(cantidad, int):
            return cantidad > 0
        texto = str(cantidad).strip()
        return texto.isdigit() and int(texto) > 0


TEXTO_PROVEEDOR_INVALIDO = "Seleccione un proveedor válido."
TEXTO_PEDIDO_NO_EDITABLE = "El pedido no existe o ya fue emitido."
TEXTO_CANTIDAD_INVALIDA = "La cantidad debe ser un entero positivo."
TEXTO_FUERA_DE_CATALOGO = "El artículo no pertenece al catálogo del proveedor."
TEXTO_CANTIDAD_SUMADA = "{nombre} ya estaba en el pedido: se sumó la cantidad."
TEXTO_SIN_LINEAS = "Debe ingresar al menos un artículo para poder generar el pedido"
TEXTO_ERROR_GUARDAR = "Error al guardar el pedido. Intente nuevamente"


HORAS_BORRADOR_ABANDONADO = 24


def _borrar_borradores_abandonados(sesion) -> None:
    """Borra los borradores (BOR-…) de hace más de HORAS_BORRADOR_ABANDONADO: pedidos que alguien empezó y
    nunca emitió. Se hace al crear un borrador nuevo, así no hace falta otra tarea del Planificador."""
    limite = configuracion.ahora() - timedelta(hours=HORAS_BORRADOR_ABANDONADO)
    viejos = sesion.scalars(select(PedidoReposicion).where(
        PedidoReposicion.estado == ESTADO_BORRADOR,
        or_(PedidoReposicion.fechaEmision.is_(None), PedidoReposicion.fechaEmision < limite))).all()
    for pedido in viejos:
        sesion.delete(pedido)  # sus líneas se borran en cascada (delete-orphan)
    if viejos:
        sesion.commit()


def _cargar_borrador(controlador, codigoPedido, sesion):
    """Pone en el controlador el pedido en construcción y su proveedor, o devuelve la alerta."""
    pedido = sesion.get(PedidoReposicion, (codigoPedido or "").strip())
    if pedido is None or pedido.estado != ESTADO_BORRADOR:
        return {"vista": "mostrarAlertaPedido", "texto": TEXTO_PEDIDO_NO_EDITABLE}
    controlador.pedidoReposicion = pedido
    controlador.proveedor = pedido.proveedor
    return None


def _articulo(articulo) -> dict:
    return {"codigo": articulo.codigo, "nombre": articulo.nombre,
            "precioUnitario": str(articulo.precioUnitario), "stockActual": articulo.stockActual}


def _respuesta(vista, pedido, **extra) -> dict:
    """Estado del pedido para la Vista: tablaLineasPedido y lblTotalPedido (EX 7.1: sin perder datos)."""
    respuesta = {"vista": vista}
    if pedido is not None:
        respuesta.update({
            "codigoPedido": pedido.codigoPedido,
            "estado": pedido.estado,
            "fechaEmision": pedido.fechaEmision,
            "proveedor": {"ruc": pedido.proveedor.ruc, "razonSocial": pedido.proveedor.razonSocial},
            "tablaLineasPedido": [
                {"codigoArticulo": l.codigoArticulo, "nombre": l.articulo.nombre if l.articulo else None,
                 "cantidad": l.cantidad, "precioUnitario": str(l.precioUnitario), "subtotal": str(l.subtotal)}
                for l in pedido.lineasPedido
            ],
            "lblTotalPedido": str(pedido.total),
        })
    respuesta.update({k: v for k, v in extra.items() if v is not None})
    return respuesta

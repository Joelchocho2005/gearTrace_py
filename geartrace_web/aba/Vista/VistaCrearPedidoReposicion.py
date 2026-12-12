"""VistaCrearPedidoReposicion: clase del diagrama «ABA - Proveedores y Abastecimiento» (pantalla de CU-ABA-05)."""
from __future__ import annotations

from nucleo_web import cliente_api
from nucleo_web.plantillas import renderizar_bloque

PLANTILLA = "aba/VistaCrearPedidoReposicion.html"


def _codigo_pedido(datos) -> str:
    """Código del pedido en construcción (campo oculto del formulario; no es atributo del diagrama)."""
    return ((datos.get("codigoPedido") if datos else "") or "").strip()


class VistaCrearPedidoReposicion:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.cmbProveedorDestinatario = None
        self.cmbArticuloCatalogo = None
        self.txtCantidadSolicitada = None
        self.tablaLineasPedido = None
        self.lblTotalPedido = None

    def onAgregarArticuloClick(self, datos=None):
        """Botón «Agregar al pedido» → agregarArticulo() con cmbArticuloCatalogo y txtCantidadSolicitada.
        `datos` (DatosFormulario) trae el codigoPedido del pedido en construcción."""
        respuesta = cliente_api.llamar("POST", f"/aba/pedidos/{_codigo_pedido(datos)}/lineas", json={
            "cmbArticuloCatalogo": self.cmbArticuloCatalogo or "",
            "txtCantidadSolicitada": self.txtCantidadSolicitada or ""})
        if respuesta.vista == "mostrarCatalogo":
            return self.mostrarCatalogo(respuesta)
        return self.mostrarAlertaPedido(respuesta)  # ALT 3.1 cantidad no válida y afines

    def onConfirmarEmitirPedidoClick(self, datos=None):
        """Botón «Confirmar y emitir pedido» → confirmarEmitirPedido() (EX 5.1 sin líneas, EX 7.1 error de BD)."""
        respuesta = cliente_api.llamar("POST", f"/aba/pedidos/{_codigo_pedido(datos)}/emitir")
        if respuesta.vista == "mostrarResumenPedido":
            return self.mostrarResumenPedido(respuesta)
        return self.mostrarAlertaPedido(respuesta)

    def mostrarResumenPedido(self, datos):
        """Resumen del pedido emitido (código, fecha, estado «Generado», líneas, total) y su PDF."""
        self.tablaLineasPedido = datos.get("tablaLineasPedido") or []
        self.lblTotalPedido = datos.get("lblTotalPedido")
        html = renderizar_bloque(PLANTILLA, "panelDetalle", vista=self, datos=datos, emitido=True, oob=True)
        html += renderizar_bloque(PLANTILLA, "pedidoEnCurso", codigoPedido="", oob=True)
        n = len(self.tablaLineasPedido)
        html += renderizar_bloque(
            PLANTILLA, "mensajes", oob=True,
            texto=f"Pedido {datos.get('codigoPedido')} emitido con {n} {'artículo' if n == 1 else 'artículos'} "
                  f"y estado «{datos.get('estado')}».")
        return html

    def mostrarAlertaPedido(self, datos):
        """Avisos de validarCantidad, tieneLineas y guardar. Si la respuesta trae el pedido, la tabla se
        vuelve a dibujar con sus líneas: en EX 7.1 no se pierde nada de lo que había en pantalla."""
        html = renderizar_bloque(PLANTILLA, "mensajes", texto=datos.texto, oob=True)
        if datos.get("tablaLineasPedido") is not None:
            self.tablaLineasPedido = datos.get("tablaLineasPedido")
            self.lblTotalPedido = datos.get("lblTotalPedido")
            html += renderizar_bloque(PLANTILLA, "panelDetalle", vista=self, datos=datos, oob=True)
        return html

    def onSeleccionarProveedorClick(self):
        """Botón «Ver catálogo» → seleccionarProveedor() con cmbProveedorDestinatario: crea el pedido."""
        respuesta = cliente_api.llamar("POST", "/aba/pedidos",
                                       json={"cmbProveedorDestinatario": self.cmbProveedorDestinatario or ""})
        if respuesta.vista == "mostrarCatalogo":
            return self.mostrarCatalogo(respuesta)
        return self.mostrarAlertaPedido(respuesta)

    def mostrarCatalogo(self, datos):
        """Lista «Artículo del catálogo» del proveedor y el detalle del pedido con su total. Si el artículo
        ya estaba (ALT 3.2), su línea se resalta y se muestra el aviso dentro del panel."""
        self.tablaLineasPedido = datos.get("tablaLineasPedido") or []
        self.lblTotalPedido = datos.get("lblTotalPedido")
        resaltada = self.cmbArticuloCatalogo if datos.get("aviso") else None
        html = ""
        if not self.cmbArticuloCatalogo:
            # Solo al elegir proveedor (cambia el catálogo). Al agregar una línea no se redibuja: si el
            # usuario ya eligió el artículo siguiente mientras llegaba la respuesta, no se le cambia.
            html += renderizar_bloque(PLANTILLA, "campoArticulo", vista=self, catalogo=datos.get("catalogo") or [],
                                      oob=True)
        html += renderizar_bloque(PLANTILLA, "pedidoEnCurso", codigoPedido=datos.get("codigoPedido"), oob=True)
        html += renderizar_bloque(PLANTILLA, "panelDetalle", vista=self, datos=datos, resaltada=resaltada,
                                  activo=True, oob=True)
        html += renderizar_bloque(PLANTILLA, "mensajes", oob=True)
        return html

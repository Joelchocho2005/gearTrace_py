"""ControladorEmitirFacturaInterna: clase del diagrama «FIN - Facturación y Contabilidad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

from geartrace.fin.Modelo.Comprobante import ESTADO_PENDIENTE_COBRO, Comprobante
from geartrace.nucleo_comun import configuracion
from geartrace.nucleo_comun.correlativos import siguiente_codigo
from geartrace.nucleo_comun.documentos_pdf import generar_pdf, html_documento
from geartrace.seg import permisos
from geartrace.ser.Modelo.OrdenDeTrabajo import ESTADO_CONCLUIDO

if TYPE_CHECKING:
    from geartrace.fin.Modelo.Cargo import Cargo
    from geartrace.seg.Controlador.ControladorAuditoria import ControladorAuditoria
    from geartrace.ser.Controlador.ControladorConsultarAvanceServicio import ControladorConsultarAvanceServicio
    from geartrace.ser.Controlador.ControladorConsultarHistorialVehiculo import ControladorConsultarHistorialVehiculo
    from geartrace.fin.Controlador.ControladorGenerarCargoRepuesto import ControladorGenerarCargoRepuesto
    from geartrace.fin.Controlador.ControladorGenerarCargoServicio import ControladorGenerarCargoServicio
    from geartrace.cli.Controlador.ControladorGestionarClientes import ControladorGestionarClientes
    from geartrace.cli.Controlador.ControladorNotificacionesServicio import ControladorNotificacionesServicio
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.fin.Vista.OutBoundFacturacionElectronica import OutBoundFacturacionElectronica


class ControladorEmitirFacturaInterna:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        facturacionElectronica: OutBoundFacturacionElectronica | None = None,
        generarCargoServicio: ControladorGenerarCargoServicio | None = None,
        generarCargoRepuesto: ControladorGenerarCargoRepuesto | None = None,
        consultarAvanceServicio: ControladorConsultarAvanceServicio | None = None,
        consultarHistorialVehiculo: ControladorConsultarHistorialVehiculo | None = None,
        gestionarClientes: ControladorGestionarClientes | None = None,
        validarRol: ControladorValidarRol | None = None,
        auditoria: ControladorAuditoria | None = None,
        notificacionesServicio: ControladorNotificacionesServicio | None = None,
    ) -> None:
        self.comprobante: Comprobante | None = None
        self.cargo: Cargo | None = None
        self.facturacionElectronica = facturacionElectronica
        self.generarCargoServicio = generarCargoServicio
        self.generarCargoRepuesto = generarCargoRepuesto
        self.consultarAvanceServicio = consultarAvanceServicio
        self.consultarHistorialVehiculo = consultarHistorialVehiculo
        self.gestionarClientes = gestionarClientes
        self.validarRol = validarRol
        self.auditoria = auditoria
        self.notificacionesServicio = notificacionesServicio

    def solicitarOrdenesPendientes(self, datos, sesion):
        """CU-FIN-01 pasos 1-2 (docs/secuencias.md 1-4): OT «Concluido» sin comprobante vigente."""
        self.validarRol.validarRol(datos.usuario, permisos.EMITIR_FACTURA)
        ordenes = self.consultarAvanceServicio.listarOrdenes(sesion)  # 3. listarOrdenes()
        facturadas = Comprobante.obtenerOrdenesFacturadas(sesion)
        pendientes = [o for o in ordenes if o.estado == ESTADO_CONCLUIDO and o.codigoOrden not in facturadas]
        # 4. mostrarOrdenesPendientes()
        return {"vista": "mostrarOrdenesPendientes", "tablaOrdenesPendientes": [_orden(o) for o in pendientes]}

    def seleccionarOrden(self, datos, sesion):
        """CU-FIN-01 pasos 3-4 (docs/secuencias.md 5-8), con ALT 4.1.

        Si la OT se puede facturar, responde mostrarOrdenesPendientes con «ordenSeleccionada»
        (la Vista no tiene otra operación para mostrarla; DECISIONES.md, fase 3).
        """
        self.validarRol.validarRol(datos.usuario, permisos.EMITIR_FACTURA)
        codigo = (datos.txtCodigoOrdenSeleccionada or "").strip().upper()
        orden = self.consultarAvanceServicio.obtenerAvance(codigo, sesion)  # 7. obtenerAvance(codigoOrden)
        alerta = _validar_orden(orden, codigo, sesion)
        if alerta is not None:  # alt [ALT 4.1] 8. mostrarAlertaFacturacion()
            return alerta
        return {"vista": "mostrarOrdenesPendientes", "txtCodigoOrdenSeleccionada": orden.codigoOrden,
                "ordenSeleccionada": _orden(orden, detalle=True)}

    def emitirComprobante(self, datos, sesion):
        """CU-FIN-01 pasos 5-9 (docs/secuencias.md 9-15), con ALT 6.1. Emisión en auditoría (RNF-SEC-03)."""
        self.validarRol.validarRol(datos.usuario, permisos.EMITIR_FACTURA)
        codigo = (datos.txtCodigoOrdenSeleccionada or "").strip().upper()
        orden = self.consultarAvanceServicio.obtenerAvance(codigo, sesion)
        alerta = _validar_orden(orden, codigo, sesion)  # se revalida: el estado pudo cambiar
        if alerta is not None:
            return alerta

        # 11. generarCargoServicio(codigoOrden); paso 6 / ALT 6.1: el de repuestos solo si hubo repuestos
        cargos = [self.generarCargoServicio.generarCargoServicio(orden.codigoOrden, sesion)]
        if any(a.codigoRepuesto and (a.cantidadRepuesto or 0) > 0 for a in orden.actividadesServicio):
            cargos.append(self.generarCargoRepuesto.generarCargoRepuesto(orden.codigoOrden, sesion))

        # 12. «create» Comprobante FAC-YYYY-NNN en «Pendiente de Cobro»
        fecha = configuracion.ahora()
        self.comprobante = Comprobante(
            numeroComprobante=siguiente_codigo(sesion, Comprobante.numeroComprobante, "FAC", fecha.year),
            fechaEmision=fecha, estado=ESTADO_PENDIENTE_COBRO, codigoOrden=orden.codigoOrden,
            cedulaCliente=orden.vehiculo.cedulaPropietario if orden.vehiculo else None,
        )
        self.comprobante.consolidarCargos(cargos)  # 13. consolidarCargos(cargos)
        try:
            self.comprobante.guardar(sesion)       # 14. guardar()
        except Exception:
            return {"vista": "mostrarAlertaFacturacion", "texto": TEXTO_ERROR_GUARDAR}
        self.auditoria.registrarAccion(
            datos.usuario, f"Emisión de comprobante {self.comprobante.numeroComprobante} "
                           f"(OT {orden.codigoOrden}, total $ {self.comprobante.total})", sesion)
        # 15. mostrarComprobanteEmitido()
        return {"vista": "mostrarComprobanteEmitido", **_comprobante(self.comprobante)}

    def procesarAutorizacion(self, numeroAutorizacion):
        raise NotImplementedError("Fase 8")

    def generarPdf(self, comprobante, datos, sesion):
        """PDF interno del comprobante (RF-FIN-01, botón «Descargar PDF»). `comprobante` es el
        número o el Comprobante. Devuelve los bytes, o None si no existe."""
        self.validarRol.validarRol(datos.usuario, permisos.EMITIR_FACTURA)
        if not isinstance(comprobante, Comprobante):
            comprobante = sesion.get(Comprobante, (comprobante or "").strip().upper())
        if comprobante is None:
            return None
        self.comprobante = comprobante
        info = _comprobante(comprobante)
        html = html_documento(
            titulo=f"Comprobante interno {comprobante.numeroComprobante}",
            datos=[("Orden de trabajo", comprobante.codigoOrden or ""),
                   ("Cliente (cédula/RUC)", comprobante.cedulaCliente or ""),
                   ("Fecha de emisión", comprobante.fechaEmision.strftime("%d/%m/%Y %H:%M")
                    if comprobante.fechaEmision else ""),
                   ("Estado", comprobante.estado or ""),
                   ("Emitido por", "el taller (comprobante interno, sin validez tributaria)")],
            columnas=["Tipo", "Concepto", "Monto"],
            filas=[[c["tipo"], c["concepto"], f"$ {c['monto']}"] for c in info["cargos"]],
            total=f"$ {comprobante.total}",
        )
        return generar_pdf(html)


TEXTO_ORDEN_NO_EXISTE = "La OT {codigo} no existe."
TEXTO_NO_CONCLUIDA = "La OT debe estar en estado Concluido"
TEXTO_YA_FACTURADA = "La OT {codigo} ya tiene un comprobante emitido."
TEXTO_ERROR_GUARDAR = "Error al emitir el comprobante. Intente nuevamente."


def _validar_orden(orden, codigo, sesion):
    """None si la OT se puede facturar; si no, la alerta mostrarAlertaFacturacion (ALT 4.1 y afines)."""
    if orden is None:
        return {"vista": "mostrarAlertaFacturacion", "texto": TEXTO_ORDEN_NO_EXISTE.format(codigo=codigo)}
    if orden.estado != ESTADO_CONCLUIDO:
        return {"vista": "mostrarAlertaFacturacion", "texto": TEXTO_NO_CONCLUIDA,
                "codigoOrden": orden.codigoOrden, "estado": orden.estado}
    if orden.codigoOrden in Comprobante.obtenerOrdenesFacturadas(sesion):
        return {"vista": "mostrarAlertaFacturacion", "texto": TEXTO_YA_FACTURADA.format(codigo=orden.codigoOrden)}
    return None


def _orden(orden, detalle: bool = False) -> dict:
    datos = {"codigoOrden": orden.codigoOrden, "placa": orden.placa, "estado": orden.estado,
             "fechaIngreso": orden.fechaIngreso, "motivoIngreso": orden.motivoIngreso,
             "cedulaCliente": orden.vehiculo.cedulaPropietario if orden.vehiculo else None}
    if detalle:
        datos["actividades"] = [
            {"descripcion": a.descripcion, "tiempoInvertido": str(a.tiempoInvertido),
             "codigoRepuesto": a.codigoRepuesto, "cantidadRepuesto": a.cantidadRepuesto}
            for a in orden.actividadesServicio
        ]
    return datos


def _comprobante(comprobante) -> dict:
    return {
        "numeroComprobante": comprobante.numeroComprobante,
        "fechaEmision": comprobante.fechaEmision,
        "estado": comprobante.estado,
        "codigoOrden": comprobante.codigoOrden,
        "cedulaCliente": comprobante.cedulaCliente,
        "cargos": [{"tipo": c.tipo, "concepto": c.concepto, "monto": str(c.monto)} for c in comprobante.cargos],
        "lblTotalComprobante": str(comprobante.total),
        "urlPdf": f"/fin/comprobantes/{comprobante.numeroComprobante}/pdf",
    }

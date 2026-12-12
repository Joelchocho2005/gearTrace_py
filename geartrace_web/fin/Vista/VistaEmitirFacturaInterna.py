"""VistaEmitirFacturaInterna: clase del diagrama «FIN - Facturación y Contabilidad» (pantalla de CU-FIN-01)."""
from __future__ import annotations

from nucleo_web import cliente_api
from nucleo_web.plantillas import renderizar_bloque

PLANTILLA = "fin/VistaEmitirFacturaInterna.html"


class VistaEmitirFacturaInterna:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.tablaOrdenesPendientes = None
        self.txtCodigoOrdenSeleccionada = None
        self.lblTotalComprobante = None

    def onSolicitarOrdenesPendientesClick(self):
        """Al abrir la pantalla y con el botón «Actualizar» → solicitarOrdenesPendientes()."""
        respuesta = cliente_api.llamar("GET", "/fin/ordenes-pendientes")
        if respuesta.vista == "mostrarOrdenesPendientes":
            return self.mostrarOrdenesPendientes(respuesta)
        return self.mostrarAlertaFacturacion(respuesta)

    def onSeleccionarOrdenClick(self):
        """Clic en una fila (o código escrito en txtCodigoOrdenSeleccionada) → seleccionarOrden()."""
        respuesta = cliente_api.llamar("POST", "/fin/ordenes-pendientes/seleccion",
                                       json={"txtCodigoOrdenSeleccionada": self.txtCodigoOrdenSeleccionada or ""})
        if respuesta.vista == "mostrarOrdenesPendientes":
            return self.mostrarOrdenesPendientes(respuesta)
        return self.mostrarAlertaFacturacion(respuesta)  # ALT 4.1: la OT no está «Concluido»

    def onEmitirComprobanteClick(self):
        """Botón «Emitir factura» → emitirComprobante() (cargos por servicio y, si hubo, por repuestos)."""
        respuesta = cliente_api.llamar("POST", "/fin/comprobantes",
                                       json={"txtCodigoOrdenSeleccionada": self.txtCodigoOrdenSeleccionada or ""})
        if respuesta.vista == "mostrarComprobanteEmitido":
            return self.mostrarComprobanteEmitido(respuesta)
        return self.mostrarAlertaFacturacion(respuesta)

    def mostrarComprobanteEmitido(self, datos):
        """Factura emitida con su tabla de cargos, lblTotalComprobante y «Descargar PDF». Sin cargo de tipo
        «Repuesto», se avisa que la orden no registró repuestos (ALT 6.1)."""
        self.lblTotalComprobante = datos.get("lblTotalComprobante")
        cargos = datos.get("cargos") or []
        sin_repuestos = not any((c.get("tipo") or "").lower() == "repuesto" for c in cargos)
        html = renderizar_bloque(PLANTILLA, "areaFacturacion", vista=self, comprobante=datos,
                                 sin_repuestos=sin_repuestos, oob=True)
        html += renderizar_bloque(PLANTILLA, "mensajes", oob=True)
        return html

    def mostrarAlertaFacturacion(self, datos):
        """Mensaje de error (ALT 4.1 «La OT debe estar en estado Concluido» y afines); «Emitir factura»
        queda deshabilitado."""
        html = renderizar_bloque(PLANTILLA, "mensajes", texto=datos.texto, oob=True)
        html += renderizar_bloque(PLANTILLA, "panelOrdenSeleccionada", vista=self, alerta=datos, oob=True)
        return html

    def mostrarOrdenesPendientes(self, datos):
        """Tabla «Órdenes pendientes de facturar» y, si se eligió una, sus datos con «Emitir factura» habilitado."""
        html = ""
        if datos.get("tablaOrdenesPendientes") is not None:
            self.tablaOrdenesPendientes = datos.get("tablaOrdenesPendientes")
            html += renderizar_bloque(PLANTILLA, "panelOrdenes", vista=self, oob=True)
        if datos.get("ordenSeleccionada"):
            self.txtCodigoOrdenSeleccionada = datos.get("txtCodigoOrdenSeleccionada")
            html += renderizar_bloque(PLANTILLA, "panelOrdenSeleccionada", vista=self,
                                      orden=datos.get("ordenSeleccionada"), oob=True)
        html += renderizar_bloque(PLANTILLA, "mensajes", oob=True)
        return html

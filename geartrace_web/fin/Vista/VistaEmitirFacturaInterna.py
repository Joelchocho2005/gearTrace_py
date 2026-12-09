"""VistaEmitirFacturaInterna: clase del diagrama «FIN - Facturación y Contabilidad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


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
        raise NotImplementedError("Fase 4")

    def onSeleccionarOrdenClick(self):
        raise NotImplementedError("Fase 4")

    def onEmitirComprobanteClick(self):
        raise NotImplementedError("Fase 4")

    def mostrarComprobanteEmitido(self):
        raise NotImplementedError("Fase 4")

    def mostrarAlertaFacturacion(self):
        raise NotImplementedError("Fase 4")

    def mostrarOrdenesPendientes(self):
        raise NotImplementedError("Fase 4")

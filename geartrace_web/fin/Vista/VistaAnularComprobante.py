"""VistaAnularComprobante: clase del diagrama «FIN - Facturación y Contabilidad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class VistaAnularComprobante:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtNumeroComprobante = None
        self.txtMotivoAnulacion = None

    def onAnularComprobanteClick(self):
        raise NotImplementedError("Fase 8")

    def mostrarComprobanteAnulado(self):
        raise NotImplementedError("Fase 8")

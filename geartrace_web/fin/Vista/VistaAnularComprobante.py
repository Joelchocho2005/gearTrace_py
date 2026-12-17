"""VistaAnularComprobante: clase del diagrama «FIN - Facturación y Contabilidad»."""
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
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarComprobanteAnulado(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

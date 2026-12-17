"""VistaRegistrarPago: clase del diagrama «FIN - Facturación y Contabilidad»."""
from __future__ import annotations


class VistaRegistrarPago:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtNumeroComprobante = None
        self.txtMontoPagado = None
        self.cmbMetodoPago = None

    def onRegistrarPagoClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarConfirmacionPago(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

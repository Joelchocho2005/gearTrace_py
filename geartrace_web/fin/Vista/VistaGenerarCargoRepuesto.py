"""VistaGenerarCargoRepuesto: clase del diagrama «FIN - Facturación y Contabilidad»."""
from __future__ import annotations


class VistaGenerarCargoRepuesto:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtCodigoOrden = None
        self.tablaRepuestosConsumidos = None
        self.lblMontoRepuestos = None

    def onCalcularCargoRepuestoClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarCargoRepuestos(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

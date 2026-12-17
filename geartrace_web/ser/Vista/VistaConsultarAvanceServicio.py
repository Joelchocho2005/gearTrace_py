"""VistaConsultarAvanceServicio: clase del diagrama «SER - Vehículos y Servicio Técnico»."""
from __future__ import annotations


class VistaConsultarAvanceServicio:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtPlacaOCodigoOrden = None
        self.lblEstadoActualOrden = None
        self.lblPorcentajeAvance = None

    def onConsultarAvanceClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarAvanceServicio(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

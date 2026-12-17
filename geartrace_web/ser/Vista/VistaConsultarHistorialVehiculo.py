"""VistaConsultarHistorialVehiculo: clase del diagrama «SER - Vehículos y Servicio Técnico»."""
from __future__ import annotations


class VistaConsultarHistorialVehiculo:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtPlacaVehiculo = None
        self.tablaHistorialOrdenes = None

    def onConsultarHistorialClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarHistorialVehiculo(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

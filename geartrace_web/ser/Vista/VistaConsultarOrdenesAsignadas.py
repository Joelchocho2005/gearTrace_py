"""VistaConsultarOrdenesAsignadas: clase del diagrama «SER - Vehículos y Servicio Técnico»."""
from __future__ import annotations


class VistaConsultarOrdenesAsignadas:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.tablaOrdenesMecanico = None
        self.cmbFiltroEstado = None

    def onSeleccionarOrdenClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarOrdenesAsignadas(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

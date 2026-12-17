"""VistaAsignarMecanico: clase del diagrama «SER - Vehículos y Servicio Técnico»."""
from __future__ import annotations


class VistaAsignarMecanico:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtCodigoOrden = None
        self.cmbMecanicoDisponible = None

    def onAsignarMecanicoClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarMecanicoAsignado(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

"""VistaActualizarAvanceServicio: clase del diagrama «SER - Vehículos y Servicio Técnico»."""
from __future__ import annotations


class VistaActualizarAvanceServicio:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtCodigoOrden = None
        self.cmbNuevoEstadoOrden = None
        self.txtNotaAvance = None

    def onActualizarAvanceClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarEstadoActualizado(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

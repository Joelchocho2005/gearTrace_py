"""VistaRegistrarDiagnostico: clase del diagrama «SER - Vehículos y Servicio Técnico»."""
from __future__ import annotations


class VistaRegistrarDiagnostico:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtCodigoOrden = None
        self.txtHallazgosTecnicos = None
        self.txtObservaciones = None

    def onGuardarDiagnosticoClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarDiagnosticoRegistrado(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

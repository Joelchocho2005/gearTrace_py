"""VistaRegistrarDiagnostico: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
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
        raise NotImplementedError("Fase 8")

    def mostrarDiagnosticoRegistrado(self):
        raise NotImplementedError("Fase 8")

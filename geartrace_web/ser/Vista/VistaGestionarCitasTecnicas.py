"""VistaGestionarCitasTecnicas: clase del diagrama «SER - Vehículos y Servicio Técnico»."""
from __future__ import annotations


class VistaGestionarCitasTecnicas:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.tablaCitasPendientes = None
        self.txtFechaProgramada = None

    def onProgramarCitaClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def onCancelarCitaClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarListadoCitas(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

"""VistaGestionarCitasTecnicas: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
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
        raise NotImplementedError("Fase 8")

    def onCancelarCitaClick(self):
        raise NotImplementedError("Fase 8")

    def mostrarListadoCitas(self):
        raise NotImplementedError("Fase 8")

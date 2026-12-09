"""VistaConsultarHistorialVehiculo: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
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
        raise NotImplementedError("Fase 8")

    def mostrarHistorialVehiculo(self):
        raise NotImplementedError("Fase 8")

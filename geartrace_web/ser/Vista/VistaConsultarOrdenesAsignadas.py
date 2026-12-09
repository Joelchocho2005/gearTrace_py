"""VistaConsultarOrdenesAsignadas: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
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
        raise NotImplementedError("Fase 8")

    def mostrarOrdenesAsignadas(self):
        raise NotImplementedError("Fase 8")

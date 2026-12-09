"""VistaConsultarAvanceServicio: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class VistaConsultarAvanceServicio:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtPlacaOCodigoOrden = None
        self.lblEstadoActualOrden = None
        self.lblPorcentajeAvance = None

    def onConsultarAvanceClick(self):
        raise NotImplementedError("Fase 8")

    def mostrarAvanceServicio(self):
        raise NotImplementedError("Fase 8")

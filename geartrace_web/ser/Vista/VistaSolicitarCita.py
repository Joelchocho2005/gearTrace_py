"""VistaSolicitarCita: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class VistaSolicitarCita:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.cmbVehiculoCliente = None
        self.txtFechaPreferida = None
        self.txtMotivoCita = None

    def onSolicitarCitaClick(self):
        raise NotImplementedError("Fase 8")

    def mostrarConfirmacionCita(self):
        raise NotImplementedError("Fase 8")

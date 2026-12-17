"""VistaSolicitarCita: clase del diagrama «SER - Vehículos y Servicio Técnico»."""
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
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarConfirmacionCita(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

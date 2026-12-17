"""VistaNotificacionesServicio: clase del diagrama «CLI - Clientes»."""
from __future__ import annotations


class VistaNotificacionesServicio:
    """
    Módulo: Gestión de Clientes (CLI)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.tablaNotificacionesCliente = None
        self.lblEstadoNotificacion = None

    def onConsultarNotificacionesClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarNotificacionesServicio(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

"""VistaGestionarSolicitudesReclamos: clase del diagrama «CLI - Clientes»."""
from __future__ import annotations


class VistaGestionarSolicitudesReclamos:
    """
    Módulo: Gestión de Clientes (CLI)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.tablaSolicitudesPendientes = None
        self.cmbEstadoResolucion = None
        self.txtRespuestaGerencia = None

    def onAtenderSolicitudClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarListadoSolicitudes(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

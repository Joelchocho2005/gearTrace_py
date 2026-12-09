"""VistaGestionarSolicitudesReclamos: clase del diagrama «CLI - Clientes». Generado por herramientas/generar_esqueleto.py."""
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
        raise NotImplementedError("Fase 8")

    def mostrarListadoSolicitudes(self):
        raise NotImplementedError("Fase 8")

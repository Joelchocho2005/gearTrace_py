"""ControladorGestionarSolicitudesReclamos: clase del diagrama «CLI - Clientes»."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.cli.Modelo.NotificacionServicio import NotificacionServicio
    from geartrace.cli.Modelo.SolicitudReclamo import SolicitudReclamo


class ControladorGestionarSolicitudesReclamos:
    """
    Módulo: Gestión de Clientes (CLI)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, validarRol: ControladorValidarRol | None = None) -> None:
        self.solicitudReclamo: SolicitudReclamo | None = None
        self.notificacionServicio: NotificacionServicio | None = None
        self.validarRol = validarRol

    def atenderSolicitud(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

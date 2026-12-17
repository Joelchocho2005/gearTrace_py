"""ControladorNotificacionesServicio: clase del diagrama «CLI - Clientes»."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.cli.Modelo.Cliente import Cliente
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.cli.Modelo.NotificacionServicio import NotificacionServicio


class ControladorNotificacionesServicio:
    """
    Módulo: Gestión de Clientes (CLI)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, validarRol: ControladorValidarRol | None = None) -> None:
        self.cliente: Cliente | None = None
        self.notificacionServicio: NotificacionServicio | None = None
        self.validarRol = validarRol

    def consultarNotificaciones(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def registrarNotificacion(self, cedulaCliente, mensaje):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

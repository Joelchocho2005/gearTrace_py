"""ControladorRegistrarSolicitudReclamo: clase del diagrama «CLI - Clientes». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.cli.Modelo.Cliente import Cliente
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.cli.Modelo.SolicitudReclamo import SolicitudReclamo


class ControladorRegistrarSolicitudReclamo:
    """
    Módulo: Gestión de Clientes (CLI)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, validarRol: ControladorValidarRol | None = None) -> None:
        self.cliente: Cliente | None = None
        self.solicitudReclamo: SolicitudReclamo | None = None
        self.validarRol = validarRol

    def enviarSolicitudReclamo(self):
        raise NotImplementedError("Fase 8")

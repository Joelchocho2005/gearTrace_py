"""ControladorCerrarSesion: clase del diagrama «SEG - Usuarios y Seguridad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.seg.Controlador.ControladorAuditoria import ControladorAuditoria
    from geartrace.seg.Modelo.Sesion import Sesion


class ControladorCerrarSesion:
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, auditoria: ControladorAuditoria | None = None) -> None:
        self.sesion: Sesion | None = None
        self.auditoria = auditoria

    def cerrarSesion(self):
        raise NotImplementedError("Fase 3")

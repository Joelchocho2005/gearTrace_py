"""ControladorIniciarSesion: clase del diagrama «SEG - Usuarios y Seguridad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.seg.Controlador.ControladorAuditoria import ControladorAuditoria
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.seg.Modelo.Sesion import Sesion
    from geartrace.seg.Modelo.Usuario import Usuario


class ControladorIniciarSesion:
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        validarRol: ControladorValidarRol | None = None,
        auditoria: ControladorAuditoria | None = None,
    ) -> None:
        self.usuario: Usuario | None = None
        self.sesion: Sesion | None = None
        self.validarRol = validarRol
        self.auditoria = auditoria

    def iniciarSesion(self):
        raise NotImplementedError("Fase 3")

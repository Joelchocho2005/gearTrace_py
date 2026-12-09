"""ControladorGestionarCuentasUsuario: clase del diagrama «SEG - Usuarios y Seguridad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.seg.Controlador.ControladorAsignarRolesPermisos import ControladorAsignarRolesPermisos
    from geartrace.seg.Controlador.ControladorAuditoria import ControladorAuditoria
    from geartrace.seg.Modelo.Usuario import Usuario


class ControladorGestionarCuentasUsuario:
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        asignarRolesPermisos: ControladorAsignarRolesPermisos | None = None,
        auditoria: ControladorAuditoria | None = None,
    ) -> None:
        self.usuario: Usuario | None = None
        self.asignarRolesPermisos = asignarRolesPermisos
        self.auditoria = auditoria

    def guardarUsuario(self):
        raise NotImplementedError("Fase 8")

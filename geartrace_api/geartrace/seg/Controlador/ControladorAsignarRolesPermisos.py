"""ControladorAsignarRolesPermisos: clase del diagrama «SEG - Usuarios y Seguridad»."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.seg.Modelo.Permiso import Permiso
    from geartrace.seg.Modelo.Rol import Rol
    from geartrace.seg.Modelo.Usuario import Usuario


class ControladorAsignarRolesPermisos:
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.usuario: Usuario | None = None
        self.rol: Rol | None = None
        self.permiso: Permiso | None = None

    def asignarRolPermisos(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def asignarRolInicial(self, usuario):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

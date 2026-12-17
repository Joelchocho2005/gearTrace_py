"""ControladorPerfilContrasena: clase del diagrama «SEG - Usuarios y Seguridad»."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.seg.Modelo.Usuario import Usuario


class ControladorPerfilContrasena:
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.usuario: Usuario | None = None

    def actualizarPerfil(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def cambiarContrasena(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

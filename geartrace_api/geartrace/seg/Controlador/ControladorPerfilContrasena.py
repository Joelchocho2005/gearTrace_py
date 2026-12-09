"""ControladorPerfilContrasena: clase del diagrama «SEG - Usuarios y Seguridad». Generado por herramientas/generar_esqueleto.py."""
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
        raise NotImplementedError("Fase 8")

    def cambiarContrasena(self):
        raise NotImplementedError("Fase 8")

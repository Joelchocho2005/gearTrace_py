"""Permiso: clase del diagrama «SEG - Usuarios y Seguridad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class Permiso:
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.idPermiso: int | None = None
        self.nombre: str | None = None
        self.descripcion: str | None = None

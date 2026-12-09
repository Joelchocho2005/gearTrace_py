"""Sesion: clase del diagrama «SEG - Usuarios y Seguridad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from datetime import date


class Sesion:
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.idSesion: int | None = None
        self.token: str | None = None
        self.fechaInicio: date | None = None
        self.fechaExpiracion: date | None = None

"""Gerente: clase del diagrama «SEG - Usuarios y Seguridad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from geartrace.seg.Modelo.Usuario import Usuario


class Gerente(Usuario):
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        super().__init__()
        self.areaResponsable: str | None = None

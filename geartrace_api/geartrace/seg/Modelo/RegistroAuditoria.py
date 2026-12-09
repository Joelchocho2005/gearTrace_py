"""RegistroAuditoria: clase del diagrama «SEG - Usuarios y Seguridad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from datetime import date


class RegistroAuditoria:
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.idRegistro: int | None = None
        self.accion: str | None = None
        self.fechaHora: date | None = None
        self.detalle: str | None = None

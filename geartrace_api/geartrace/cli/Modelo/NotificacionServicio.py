"""NotificacionServicio: clase del diagrama «CLI - Clientes». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from datetime import date


class NotificacionServicio:
    """
    Módulo: Gestión de Clientes (CLI)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.idNotificacion: int | None = None
        self.mensaje: str | None = None
        self.fechaEnvio: date | None = None
        self.leida: bool | None = None

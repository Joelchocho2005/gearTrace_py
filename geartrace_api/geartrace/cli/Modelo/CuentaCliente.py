"""CuentaCliente: clase del diagrama «CLI - Clientes». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from datetime import date


class CuentaCliente:
    """
    Módulo: Gestión de Clientes (CLI)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.correo: str | None = None
        self.contrasenaCifrada: str | None = None
        self.fechaRegistro: date | None = None
        self.activa: bool | None = None

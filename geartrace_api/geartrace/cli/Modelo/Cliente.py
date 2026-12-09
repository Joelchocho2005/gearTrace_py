"""Cliente: clase del diagrama «CLI - Clientes». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class Cliente:
    """
    Módulo: Gestión de Clientes (CLI)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.cedulaRuc: str | None = None
        self.nombresCompletos: str | None = None
        self.telefono: str | None = None
        self.direccion: str | None = None
        self.correo: str | None = None

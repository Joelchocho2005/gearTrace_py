"""Usuario: clase del diagrama «SEG - Usuarios y Seguridad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class Usuario:
    """
    Módulo: Gestión de Usuarios y Seguridad (SEG)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.idUsuario: int | None = None
        self.nombreUsuario: str | None = None
        self.correo: str | None = None
        self.contrasenaCifrada: str | None = None
        self.activo: bool | None = None

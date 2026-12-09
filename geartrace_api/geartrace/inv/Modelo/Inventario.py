"""Inventario: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from datetime import date


class Inventario:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.idInventario: int | None = None
        self.fechaActualizacion: date | None = None
        self.totalArticulos: int | None = None

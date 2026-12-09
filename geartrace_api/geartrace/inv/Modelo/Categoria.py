"""Categoria: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class Categoria:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.idCategoria: int | None = None
        self.nombre: str | None = None
        self.descripcion: str | None = None

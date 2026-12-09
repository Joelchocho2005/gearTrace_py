"""Articulo: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from decimal import Decimal


class Articulo:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.codigo: str | None = None
        self.nombre: str | None = None
        self.descripcion: str | None = None
        self.stockActual: int | None = None
        self.stockMinimo: int | None = None
        self.precioUnitario: Decimal | None = None
        self.activo: bool | None = None

    def consultarCoincidencias(self, criterio):
        raise NotImplementedError("Fase 2")

    def esStockBajo(self):
        raise NotImplementedError("Fase 2")

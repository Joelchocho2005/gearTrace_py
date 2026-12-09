"""Caja: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class Caja:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.codigoCaja: str | None = None
        self.estante: str | None = None
        self.descripcion: str | None = None

    def consultarPorArticulo(self, codigoArticulo):
        raise NotImplementedError("Fase 2")

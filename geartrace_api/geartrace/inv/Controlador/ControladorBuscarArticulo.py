"""ControladorBuscarArticulo: clase del diagrama «INV - Inventario y Almacén»."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.inv.Modelo.Articulo import Articulo
    from geartrace.inv.Modelo.Inventario import Inventario


class ControladorBuscarArticulo:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.inventario: Inventario | None = None
        self.articulo: Articulo | None = None

    def buscarArticulo(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def buscarPorCriterio(self, criterio):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

"""ControladorBuscarArticulo: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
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
        raise NotImplementedError("Fase 8")

    def buscarPorCriterio(self, criterio):
        raise NotImplementedError("Fase 8")

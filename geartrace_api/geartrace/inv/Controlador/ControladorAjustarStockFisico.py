"""ControladorAjustarStockFisico: clase del diagrama «INV - Inventario y Almacén»."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.inv.Modelo.AjusteStock import AjusteStock
    from geartrace.inv.Modelo.Articulo import Articulo
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.inv.Modelo.Inventario import Inventario


class ControladorAjustarStockFisico:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, validarRol: ControladorValidarRol | None = None) -> None:
        self.inventario: Inventario | None = None
        self.articulo: Articulo | None = None
        self.ajusteStock: AjusteStock | None = None
        self.validarRol = validarRol

    def confirmarAjuste(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def incrementarStock(self, codigoArticulo, cantidad):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

"""ControladorConsultarInventario: clase del diagrama «INV - Inventario y Almacén»."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.inv.Modelo.Articulo import Articulo
    from geartrace.inv.Modelo.Caja import Caja
    from geartrace.inv.Modelo.Categoria import Categoria
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.inv.Modelo.Inventario import Inventario


class ControladorConsultarInventario:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, validarRol: ControladorValidarRol | None = None) -> None:
        self.inventario: Inventario | None = None
        self.articulo: Articulo | None = None
        self.categoria: Categoria | None = None
        self.caja: Caja | None = None
        self.validarRol = validarRol

    def filtrarInventario(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def consultarDisponibilidad(self, codigoArticulo):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

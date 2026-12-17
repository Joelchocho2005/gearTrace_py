"""VistaConsultarInventario: clase del diagrama «INV - Inventario y Almacén»."""
from __future__ import annotations


class VistaConsultarInventario:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtFiltroBusqueda = None
        self.cmbCategoriaFiltro = None
        self.tablaInventario = None

    def onFiltrarInventarioClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarListadoInventario(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

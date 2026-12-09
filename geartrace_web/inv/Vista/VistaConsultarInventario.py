"""VistaConsultarInventario: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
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
        raise NotImplementedError("Fase 8")

    def mostrarListadoInventario(self):
        raise NotImplementedError("Fase 8")

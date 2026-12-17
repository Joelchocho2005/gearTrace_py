"""VistaGestionarCatalogoArticulos: clase del diagrama «INV - Inventario y Almacén»."""
from __future__ import annotations


class VistaGestionarCatalogoArticulos:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtCodigoArticulo = None
        self.txtNombreArticulo = None
        self.cmbCategoria = None
        self.txtStockMinimo = None

    def onGuardarArticuloClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def onEliminarArticuloClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarCatalogo(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

"""VistaRegistrarUsoRepuesto: clase del diagrama «INV - Inventario y Almacén»."""
from __future__ import annotations


class VistaRegistrarUsoRepuesto:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtCodigoArticulo = None
        self.txtCantidadUsada = None

    def onRegistrarConsumoClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarConsumoRegistrado(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

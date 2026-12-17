"""VistaAjustarStockFisico: clase del diagrama «INV - Inventario y Almacén»."""
from __future__ import annotations


class VistaAjustarStockFisico:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtCodigoArticulo = None
        self.txtCantidadFisica = None
        self.txtMotivoAjuste = None

    def onConfirmarAjusteClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarStockActualizado(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

"""VistaAjustarStockFisico: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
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
        raise NotImplementedError("Fase 8")

    def mostrarStockActualizado(self):
        raise NotImplementedError("Fase 8")

"""VistaGestionarCatalogoArticulos: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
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
        raise NotImplementedError("Fase 8")

    def onEliminarArticuloClick(self):
        raise NotImplementedError("Fase 8")

    def mostrarCatalogo(self):
        raise NotImplementedError("Fase 8")

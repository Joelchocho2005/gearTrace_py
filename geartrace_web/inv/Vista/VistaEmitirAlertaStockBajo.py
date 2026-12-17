"""VistaEmitirAlertaStockBajo: clase del diagrama «INV - Inventario y Almacén»."""
from __future__ import annotations


class VistaEmitirAlertaStockBajo:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.tablaArticulosCriticos = None
        self.lblMensajeAlertaStock = None

    def onVerificarStockMinimoClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarAlertaStockBajo(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

"""VistaEmitirAlertaStockBajo: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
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
        raise NotImplementedError("Fase 8")

    def mostrarAlertaStockBajo(self):
        raise NotImplementedError("Fase 8")

"""OutBoundAlertaStock: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class OutBoundAlertaStock:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Vista
    Estereotipo: «boundary»
    """

    def __init__(self) -> None:
        self.codigoArticuloCritico = None
        self.stockActual = None

    def notificarStockCritico(self, codigo, stock):
        raise NotImplementedError("Fase 8")

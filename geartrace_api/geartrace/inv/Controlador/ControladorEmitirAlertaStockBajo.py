"""ControladorEmitirAlertaStockBajo: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.inv.Modelo.Articulo import Articulo
    from geartrace.inv.Vista.OutBoundAlertaStock import OutBoundAlertaStock


class ControladorEmitirAlertaStockBajo:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, alertaStock: OutBoundAlertaStock | None = None) -> None:
        self.articulo: Articulo | None = None
        self.alertaStock = alertaStock

    def verificarStockMinimo(self):
        raise NotImplementedError("Fase 8")

    def procesarVerificacionStock(self, fecha):
        raise NotImplementedError("Fase 8")

    def emitirAlerta(self, codigoArticulo):
        raise NotImplementedError("Fase 8")

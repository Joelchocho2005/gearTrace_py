"""ControladorRegistrarUsoRepuesto: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.inv.Modelo.Articulo import Articulo
    from geartrace.inv.Controlador.ControladorEmitirAlertaStockBajo import ControladorEmitirAlertaStockBajo
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.inv.Modelo.Inventario import Inventario


class ControladorRegistrarUsoRepuesto:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        emitirAlertaStockBajo: ControladorEmitirAlertaStockBajo | None = None,
        validarRol: ControladorValidarRol | None = None,
    ) -> None:
        self.inventario: Inventario | None = None
        self.articulo: Articulo | None = None
        self.emitirAlertaStockBajo = emitirAlertaStockBajo
        self.validarRol = validarRol

    def registrarConsumo(self):
        raise NotImplementedError("Fase 8")

    def descontarStock(self, codigoArticulo, cantidad):
        raise NotImplementedError("Fase 8")

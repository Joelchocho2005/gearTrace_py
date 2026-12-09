"""ControladorActivarIndicadorLed: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.inv.Modelo.Caja import Caja
    from geartrace.inv.Modelo.IndicadorLED import IndicadorLED
    from geartrace.inv.Vista.OutBoundTiraLed import OutBoundTiraLed


class ControladorActivarIndicadorLed:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, tiraLed: OutBoundTiraLed | None = None) -> None:
        self.caja: Caja | None = None
        self.indicadorLED: IndicadorLED | None = None
        self.tiraLed = tiraLed

    def activarIndicador(self, codigoCaja):
        raise NotImplementedError("Fase 8")

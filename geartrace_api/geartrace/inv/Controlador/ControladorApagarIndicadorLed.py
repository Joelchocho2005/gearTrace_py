"""ControladorApagarIndicadorLed: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.inv.Modelo.IndicadorLED import IndicadorLED
    from geartrace.inv.Vista.OutBoundTiraLed import OutBoundTiraLed


class ControladorApagarIndicadorLed:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, tiraLed: OutBoundTiraLed | None = None) -> None:
        self.indicadorLED: IndicadorLED | None = None
        self.tiraLed = tiraLed

    def confirmarRetiro(self):
        raise NotImplementedError("Fase 5")

    def procesarTiempoCumplido(self, indiceLed):
        raise NotImplementedError("Fase 5")

    def apagarIndicador(self, indiceLed):
        raise NotImplementedError("Fase 5")

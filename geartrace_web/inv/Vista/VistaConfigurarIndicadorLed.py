"""VistaConfigurarIndicadorLed: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class VistaConfigurarIndicadorLed:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.cmbCaja = None
        self.txtIndiceLed = None
        self.txtColorHex = None

    def onGuardarConfiguracionLedClick(self):
        raise NotImplementedError("Fase 8")

    def onProbarLedClick(self):
        raise NotImplementedError("Fase 8")

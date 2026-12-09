"""VistaApagarIndicadorLed: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class VistaApagarIndicadorLed:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.lblUbicacionIluminada = None
        self.lblTiempoRestante = None

    def onConfirmarRetiroClick(self):
        raise NotImplementedError("Fase 8")

    def mostrarIndicadorApagado(self):
        raise NotImplementedError("Fase 8")

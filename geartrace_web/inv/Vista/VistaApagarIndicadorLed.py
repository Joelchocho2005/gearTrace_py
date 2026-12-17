"""VistaApagarIndicadorLed: clase del diagrama «INV - Inventario y Almacén»."""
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
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarIndicadorApagado(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

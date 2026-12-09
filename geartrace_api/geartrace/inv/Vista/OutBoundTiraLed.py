"""OutBoundTiraLed: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class OutBoundTiraLed:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Vista
    Estereotipo: «boundary»
    """

    def __init__(self) -> None:
        self.indiceLed = None
        self.colorHex = None
        self.estadoEncendido = None

    def enviarEncendidoLed(self, indice, color):
        raise NotImplementedError("Fase 5")

    def enviarApagadoLed(self, indice):
        raise NotImplementedError("Fase 5")

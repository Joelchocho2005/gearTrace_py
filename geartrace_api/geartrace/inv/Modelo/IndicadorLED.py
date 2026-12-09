"""IndicadorLED: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class IndicadorLED:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.indiceLed: int | None = None
        self.colorHex: str | None = None
        self.encendido: bool | None = None
        self.tiempoLimite: int | None = None

    def consultarPorCaja(self, codigoCaja):
        raise NotImplementedError("Fase 2")

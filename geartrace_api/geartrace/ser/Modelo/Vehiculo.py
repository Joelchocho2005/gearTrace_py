"""Vehiculo: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class Vehiculo:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.placa: str | None = None
        self.marca: str | None = None
        self.modelo: str | None = None
        self.anio: int | None = None
        self.cedulaPropietario: str | None = None

    def consultarPorPlaca(self, placa):
        raise NotImplementedError("Fase 2")

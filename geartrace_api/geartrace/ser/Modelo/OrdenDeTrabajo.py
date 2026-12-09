"""OrdenDeTrabajo: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from datetime import date


class OrdenDeTrabajo:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.codigoOrden: str | None = None
        self.fechaIngreso: date | None = None
        self.kilometraje: int | None = None
        self.motivoIngreso: str | None = None
        self.estado: str | None = None
        self.porcentajeAvance: int | None = None
        self.resumenFinal: str | None = None

    def consultarOrdenActiva(self, placa):
        raise NotImplementedError("Fase 2")

    def consultarUltimoKilometraje(self, placa):
        raise NotImplementedError("Fase 2")

"""Cita: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from datetime import date


class Cita:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.idCita: int | None = None
        self.fechaPreferida: date | None = None
        self.fechaProgramada: date | None = None
        self.motivo: str | None = None
        self.estado: str | None = None

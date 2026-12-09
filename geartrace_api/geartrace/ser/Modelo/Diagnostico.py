"""Diagnostico: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from datetime import date


class Diagnostico:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.idDiagnostico: int | None = None
        self.hallazgosTecnicos: str | None = None
        self.observaciones: str | None = None
        self.fecha: date | None = None

"""Mecanico: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class Mecanico:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.idMecanico: int | None = None
        self.nombre: str | None = None
        self.especialidad: str | None = None
        self.disponible: bool | None = None

    def consultarDisponibles(self):
        raise NotImplementedError("Fase 2")

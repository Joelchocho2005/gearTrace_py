"""ActividadServicio: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from decimal import Decimal


class ActividadServicio:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.idActividad: int | None = None
        self.descripcion: str | None = None
        self.tiempoInvertido: Decimal | None = None
        self.codigoRepuesto: str | None = None
        self.cantidadRepuesto: int | None = None

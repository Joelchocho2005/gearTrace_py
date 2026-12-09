"""SolicitudReposicion: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from datetime import date


class SolicitudReposicion:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.idSolicitud: int | None = None
        self.codigoArticulo: str | None = None
        self.cantidadSugerida: int | None = None
        self.fechaSolicitud: date | None = None
        self.estado: str | None = None
        self.observacion: str | None = None

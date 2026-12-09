"""SolicitudReclamo: clase del diagrama «CLI - Clientes». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class SolicitudReclamo:
    """
    Módulo: Gestión de Clientes (CLI)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.idSolicitud: int | None = None
        self.tipo: str | None = None
        self.asunto: str | None = None
        self.descripcion: str | None = None
        self.estado: str | None = None
        self.respuesta: str | None = None

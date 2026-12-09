"""VistaRegistrarSolicitudReclamo: clase del diagrama «CLI - Clientes». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class VistaRegistrarSolicitudReclamo:
    """
    Módulo: Gestión de Clientes (CLI)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.cmbTipoRegistro = None
        self.txtAsunto = None
        self.txtDescripcionDetalle = None

    def onEnviarSolicitudReclamoClick(self):
        raise NotImplementedError("Fase 8")

    def mostrarConfirmacionRegistro(self):
        raise NotImplementedError("Fase 8")

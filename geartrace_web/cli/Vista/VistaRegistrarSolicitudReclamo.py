"""VistaRegistrarSolicitudReclamo: clase del diagrama «CLI - Clientes»."""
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
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarConfirmacionRegistro(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

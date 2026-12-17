"""VistaEvaluarSolicitudReposicion: clase del diagrama «ABA - Proveedores y Abastecimiento»."""
from __future__ import annotations


class VistaEvaluarSolicitudReposicion:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.tablaSolicitudesPendientes = None
        self.txtMotivoEvaluacion = None

    def onAprobarSolicitudClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def onRechazarSolicitudClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarEstadoSolicitud(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

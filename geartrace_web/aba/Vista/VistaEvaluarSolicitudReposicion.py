"""VistaEvaluarSolicitudReposicion: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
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
        raise NotImplementedError("Fase 8")

    def onRechazarSolicitudClick(self):
        raise NotImplementedError("Fase 8")

    def mostrarEstadoSolicitud(self):
        raise NotImplementedError("Fase 8")

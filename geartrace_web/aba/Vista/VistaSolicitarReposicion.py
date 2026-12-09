"""VistaSolicitarReposicion: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class VistaSolicitarReposicion:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.cmbArticuloRequerido = None
        self.txtCantidadSugerida = None
        self.txtObservacionSolicitud = None

    def onEnviarSolicitudClick(self):
        raise NotImplementedError("Fase 8")

    def mostrarConfirmacionSolicitud(self):
        raise NotImplementedError("Fase 8")

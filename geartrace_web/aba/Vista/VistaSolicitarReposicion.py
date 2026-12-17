"""VistaSolicitarReposicion: clase del diagrama «ABA - Proveedores y Abastecimiento»."""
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
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarConfirmacionSolicitud(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

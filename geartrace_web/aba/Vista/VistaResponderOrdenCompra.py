"""VistaResponderOrdenCompra: clase del diagrama «ABA - Proveedores y Abastecimiento»."""
from __future__ import annotations


class VistaResponderOrdenCompra:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtCodigoOrdenCompra = None
        self.cmbEstadoRespuesta = None
        self.txtObservacionProveedor = None

    def onResponderOrdenClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarConfirmacionRespuesta(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

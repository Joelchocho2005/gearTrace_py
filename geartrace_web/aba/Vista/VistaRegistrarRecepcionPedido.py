"""VistaRegistrarRecepcionPedido: clase del diagrama «ABA - Proveedores y Abastecimiento»."""
from __future__ import annotations


class VistaRegistrarRecepcionPedido:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtCodigoPedido = None
        self.tablaDetalleRecepcion = None

    def onConfirmarRecepcionClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarRecepcionRegistrada(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

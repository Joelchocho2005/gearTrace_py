"""VistaInformarFechaEntrega: clase del diagrama «ABA - Proveedores y Abastecimiento»."""
from __future__ import annotations


class VistaInformarFechaEntrega:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtCodigoOrdenCompra = None
        self.txtFechaEntregaEstimada = None

    def onInformarFechaEntregaClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarFechaRegistrada(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

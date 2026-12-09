"""VistaCrearPedidoReposicion: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class VistaCrearPedidoReposicion:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.cmbProveedorDestinatario = None
        self.cmbArticuloCatalogo = None
        self.txtCantidadSolicitada = None
        self.tablaLineasPedido = None
        self.lblTotalPedido = None

    def onAgregarArticuloClick(self):
        raise NotImplementedError("Fase 4")

    def onConfirmarEmitirPedidoClick(self):
        raise NotImplementedError("Fase 4")

    def mostrarResumenPedido(self):
        raise NotImplementedError("Fase 4")

    def mostrarAlertaPedido(self):
        raise NotImplementedError("Fase 4")

    def onSeleccionarProveedorClick(self):
        raise NotImplementedError("Fase 4")

    def mostrarCatalogo(self):
        raise NotImplementedError("Fase 4")

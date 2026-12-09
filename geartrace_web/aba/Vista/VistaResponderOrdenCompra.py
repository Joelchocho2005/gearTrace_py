"""VistaResponderOrdenCompra: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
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
        raise NotImplementedError("Fase 8")

    def mostrarConfirmacionRespuesta(self):
        raise NotImplementedError("Fase 8")

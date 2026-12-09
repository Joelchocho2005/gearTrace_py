"""VistaGenerarCargoRepuesto: clase del diagrama «FIN - Facturación y Contabilidad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class VistaGenerarCargoRepuesto:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtCodigoOrden = None
        self.tablaRepuestosConsumidos = None
        self.lblMontoRepuestos = None

    def onCalcularCargoRepuestoClick(self):
        raise NotImplementedError("Fase 8")

    def mostrarCargoRepuestos(self):
        raise NotImplementedError("Fase 8")

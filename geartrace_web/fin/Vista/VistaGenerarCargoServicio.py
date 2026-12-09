"""VistaGenerarCargoServicio: clase del diagrama «FIN - Facturación y Contabilidad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class VistaGenerarCargoServicio:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtCodigoOrden = None
        self.txtConceptoServicio = None
        self.lblMontoServicio = None

    def onCalcularCargoServicioClick(self):
        raise NotImplementedError("Fase 8")

    def mostrarCargoServicio(self):
        raise NotImplementedError("Fase 8")

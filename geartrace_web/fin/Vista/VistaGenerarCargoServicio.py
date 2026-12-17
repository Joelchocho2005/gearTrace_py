"""VistaGenerarCargoServicio: clase del diagrama «FIN - Facturación y Contabilidad»."""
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
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarCargoServicio(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

"""VistaConsultarCargos: clase del diagrama «FIN - Facturación y Contabilidad»."""
from __future__ import annotations


class VistaConsultarCargos:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtCodigoOrden = None
        self.tablaCargosOrden = None

    def onConsultarCargosClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarListadoCargos(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

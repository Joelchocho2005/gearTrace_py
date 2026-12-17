"""VistaConsultarTransacciones: clase del diagrama «FIN - Facturación y Contabilidad»."""
from __future__ import annotations


class VistaConsultarTransacciones:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtFechaInicio = None
        self.txtFechaFin = None
        self.tablaTransacciones = None

    def onFiltrarTransaccionesClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarTransacciones(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

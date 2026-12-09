"""VistaConsultarTransacciones: clase del diagrama «FIN - Facturación y Contabilidad». Generado por herramientas/generar_esqueleto.py."""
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
        raise NotImplementedError("Fase 8")

    def mostrarTransacciones(self):
        raise NotImplementedError("Fase 8")

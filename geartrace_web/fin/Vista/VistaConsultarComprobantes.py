"""VistaConsultarComprobantes: clase del diagrama «FIN - Facturación y Contabilidad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class VistaConsultarComprobantes:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtFiltroClienteOEstado = None
        self.tablaComprobantes = None

    def onConsultarComprobantesClick(self):
        raise NotImplementedError("Fase 8")

    def mostrarListadoComprobantes(self):
        raise NotImplementedError("Fase 8")

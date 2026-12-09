"""InBoundFacturacionElectronica: clase del diagrama «FIN - Facturación y Contabilidad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class InBoundFacturacionElectronica:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Vista
    Estereotipo: «boundary»
    """

    def __init__(self) -> None:
        self.numeroAutorizacion = None
        self.estadoAutorizacion = None
        self.fechaAutorizacion = None

    def recibirNotificacionAutorizacion(self, numeroComprobante, estado):
        raise NotImplementedError("Fase 3")

    def recibirResultadoAutorizacion(self, numeroAutorizacion):
        raise NotImplementedError("Fase 3")

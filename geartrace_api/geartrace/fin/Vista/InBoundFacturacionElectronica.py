"""InBoundFacturacionElectronica: clase del diagrama «FIN - Facturación y Contabilidad»."""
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

    # Frontera local sin red: no hay servicio externo que notifique.
    # Solo guarda lo recibido; procesarAutorizacion no se implementa (fuera de los 4 casos de uso).

    def recibirNotificacionAutorizacion(self, numeroComprobante, estado):
        self.estadoAutorizacion = estado
        return {"numeroComprobante": numeroComprobante, "estadoAutorizacion": estado}

    def recibirResultadoAutorizacion(self, numeroAutorizacion):
        self.numeroAutorizacion = numeroAutorizacion
        return {"numeroAutorizacion": numeroAutorizacion}

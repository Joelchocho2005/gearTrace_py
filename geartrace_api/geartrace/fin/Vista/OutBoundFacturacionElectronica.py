"""OutBoundFacturacionElectronica: clase del diagrama «FIN - Facturación y Contabilidad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class OutBoundFacturacionElectronica:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Vista
    Estereotipo: «boundary»
    """

    def __init__(self) -> None:
        self.datosComprobante = None
        self.firmaElectronica = None
        self.motivoAnulacion = None

    def enviarComprobanteElectronico(self, comprobante):
        raise NotImplementedError("Fase 3")

    def enviarAnulacionElectronica(self, numeroComprobante, motivo):
        raise NotImplementedError("Fase 3")

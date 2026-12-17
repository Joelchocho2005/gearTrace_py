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

    # Frontera local sin red (DECISIONES.md, decisión 2): el comprobante lo emite el propio taller
    # y no se conecta a ningún servicio tributario. No se usa en el flujo de CU-FIN-01.

    def enviarComprobanteElectronico(self, comprobante):
        """Registra que el comprobante fue emitido por el taller; no llama a nadie."""
        self.datosComprobante = {"numeroComprobante": comprobante.numeroComprobante,
                                 "total": str(comprobante.total), "emitidoPor": "taller"}
        return {"emitidoPorTaller": True, "numeroAutorizacion": None}

    def enviarAnulacionElectronica(self, numeroComprobante, motivo):
        """Registra el motivo de la anulación hecha por el taller; no llama a nadie."""
        self.motivoAnulacion = motivo
        return {"numeroComprobante": numeroComprobante, "anuladoPorTaller": True}

"""ControladorAnularComprobante: clase del diagrama «FIN - Facturación y Contabilidad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.fin.Modelo.Comprobante import Comprobante
    from geartrace.seg.Controlador.ControladorAuditoria import ControladorAuditoria
    from geartrace.fin.Controlador.ControladorConsultarComprobantes import ControladorConsultarComprobantes
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.fin.Vista.OutBoundFacturacionElectronica import OutBoundFacturacionElectronica


class ControladorAnularComprobante:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        facturacionElectronica: OutBoundFacturacionElectronica | None = None,
        consultarComprobantes: ControladorConsultarComprobantes | None = None,
        validarRol: ControladorValidarRol | None = None,
        auditoria: ControladorAuditoria | None = None,
    ) -> None:
        self.comprobante: Comprobante | None = None
        self.facturacionElectronica = facturacionElectronica
        self.consultarComprobantes = consultarComprobantes
        self.validarRol = validarRol
        self.auditoria = auditoria

    def anularComprobante(self):
        raise NotImplementedError("Fase 8")

    def procesarResultadoAnulacion(self, numero):
        raise NotImplementedError("Fase 8")

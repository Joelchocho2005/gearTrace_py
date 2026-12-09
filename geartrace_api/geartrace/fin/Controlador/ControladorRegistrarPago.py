"""ControladorRegistrarPago: clase del diagrama «FIN - Facturación y Contabilidad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.fin.Modelo.Comprobante import Comprobante
    from geartrace.seg.Controlador.ControladorAuditoria import ControladorAuditoria
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.fin.Modelo.Pago import Pago
    from geartrace.fin.Modelo.TransaccionTerminal import TransaccionTerminal


class ControladorRegistrarPago:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        validarRol: ControladorValidarRol | None = None,
        auditoria: ControladorAuditoria | None = None,
    ) -> None:
        self.comprobante: Comprobante | None = None
        self.pago: Pago | None = None
        self.transaccionTerminal: TransaccionTerminal | None = None
        self.validarRol = validarRol
        self.auditoria = auditoria

    def registrarPago(self):
        raise NotImplementedError("Fase 8")

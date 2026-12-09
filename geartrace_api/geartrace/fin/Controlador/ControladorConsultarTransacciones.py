"""ControladorConsultarTransacciones: clase del diagrama «FIN - Facturación y Contabilidad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.fin.Modelo.Comprobante import Comprobante
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.fin.Modelo.Pago import Pago
    from geartrace.fin.Modelo.TransaccionTerminal import TransaccionTerminal


class ControladorConsultarTransacciones:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, validarRol: ControladorValidarRol | None = None) -> None:
        self.pago: Pago | None = None
        self.comprobante: Comprobante | None = None
        self.transaccionTerminal: TransaccionTerminal | None = None
        self.validarRol = validarRol

    def filtrarTransacciones(self):
        raise NotImplementedError("Fase 8")

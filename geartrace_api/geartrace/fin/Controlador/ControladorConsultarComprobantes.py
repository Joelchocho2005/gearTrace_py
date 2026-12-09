"""ControladorConsultarComprobantes: clase del diagrama «FIN - Facturación y Contabilidad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.fin.Modelo.Comprobante import Comprobante
    from geartrace.cli.Controlador.ControladorGestionarClientes import ControladorGestionarClientes
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol


class ControladorConsultarComprobantes:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        gestionarClientes: ControladorGestionarClientes | None = None,
        validarRol: ControladorValidarRol | None = None,
    ) -> None:
        self.comprobante: Comprobante | None = None
        self.gestionarClientes = gestionarClientes
        self.validarRol = validarRol

    def consultarComprobantes(self):
        raise NotImplementedError("Fase 8")

    def obtenerComprobante(self, numero):
        raise NotImplementedError("Fase 8")

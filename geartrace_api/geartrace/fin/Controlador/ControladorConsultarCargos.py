"""ControladorConsultarCargos: clase del diagrama «FIN - Facturación y Contabilidad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.fin.Modelo.Cargo import Cargo
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol


class ControladorConsultarCargos:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, validarRol: ControladorValidarRol | None = None) -> None:
        self.cargo: Cargo | None = None
        self.validarRol = validarRol

    def consultarCargos(self):
        raise NotImplementedError("Fase 8")

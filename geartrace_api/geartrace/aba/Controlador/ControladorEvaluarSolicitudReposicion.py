"""ControladorEvaluarSolicitudReposicion: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.aba.Modelo.SolicitudReposicion import SolicitudReposicion


class ControladorEvaluarSolicitudReposicion:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, validarRol: ControladorValidarRol | None = None) -> None:
        self.solicitudReposicion: SolicitudReposicion | None = None
        self.validarRol = validarRol

    def aprobarSolicitud(self):
        raise NotImplementedError("Fase 8")

    def rechazarSolicitud(self):
        raise NotImplementedError("Fase 8")

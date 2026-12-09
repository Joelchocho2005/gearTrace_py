"""ControladorRegistrarDiagnostico: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.ser.Modelo.Diagnostico import Diagnostico
    from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo


class ControladorRegistrarDiagnostico:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, validarRol: ControladorValidarRol | None = None) -> None:
        self.ordenDeTrabajo: OrdenDeTrabajo | None = None
        self.diagnostico: Diagnostico | None = None
        self.validarRol = validarRol

    def guardarDiagnostico(self):
        raise NotImplementedError("Fase 8")

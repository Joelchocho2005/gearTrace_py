"""ControladorRegistrarActividadServicio: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.ser.Modelo.ActividadServicio import ActividadServicio
    from geartrace.inv.Controlador.ControladorRegistrarUsoRepuesto import ControladorRegistrarUsoRepuesto
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo


class ControladorRegistrarActividadServicio:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        registrarUsoRepuesto: ControladorRegistrarUsoRepuesto | None = None,
        validarRol: ControladorValidarRol | None = None,
    ) -> None:
        self.ordenDeTrabajo: OrdenDeTrabajo | None = None
        self.actividadServicio: ActividadServicio | None = None
        self.registrarUsoRepuesto = registrarUsoRepuesto
        self.validarRol = validarRol

    def registrarActividad(self):
        raise NotImplementedError("Fase 8")

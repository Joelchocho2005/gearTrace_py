"""ControladorCerrarOrdenTrabajo: clase del diagrama «SER - Vehículos y Servicio Técnico»."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo


class ControladorCerrarOrdenTrabajo:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, validarRol: ControladorValidarRol | None = None) -> None:
        self.ordenDeTrabajo: OrdenDeTrabajo | None = None
        self.validarRol = validarRol

    def cerrarOrden(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

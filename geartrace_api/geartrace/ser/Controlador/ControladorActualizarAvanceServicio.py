"""ControladorActualizarAvanceServicio: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.cli.Controlador.ControladorNotificacionesServicio import ControladorNotificacionesServicio
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo


class ControladorActualizarAvanceServicio:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        validarRol: ControladorValidarRol | None = None,
        notificacionesServicio: ControladorNotificacionesServicio | None = None,
    ) -> None:
        self.ordenDeTrabajo: OrdenDeTrabajo | None = None
        self.validarRol = validarRol
        self.notificacionesServicio = notificacionesServicio

    def actualizarAvance(self):
        raise NotImplementedError("Fase 8")

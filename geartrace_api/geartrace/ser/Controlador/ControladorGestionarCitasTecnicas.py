"""ControladorGestionarCitasTecnicas: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.ser.Modelo.Cita import Cita
    from geartrace.cli.Controlador.ControladorNotificacionesServicio import ControladorNotificacionesServicio
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol


class ControladorGestionarCitasTecnicas:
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
        self.cita: Cita | None = None
        self.validarRol = validarRol
        self.notificacionesServicio = notificacionesServicio

    def programarCita(self):
        raise NotImplementedError("Fase 8")

    def cancelarCita(self):
        raise NotImplementedError("Fase 8")

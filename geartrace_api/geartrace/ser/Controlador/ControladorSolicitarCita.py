"""ControladorSolicitarCita: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.ser.Modelo.Cita import Cita
    from geartrace.cli.Controlador.ControladorGestionarClientes import ControladorGestionarClientes
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.ser.Modelo.Vehiculo import Vehiculo


class ControladorSolicitarCita:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        gestionarClientes: ControladorGestionarClientes | None = None,
        validarRol: ControladorValidarRol | None = None,
    ) -> None:
        self.vehiculo: Vehiculo | None = None
        self.cita: Cita | None = None
        self.gestionarClientes = gestionarClientes
        self.validarRol = validarRol

    def solicitarCita(self):
        raise NotImplementedError("Fase 8")

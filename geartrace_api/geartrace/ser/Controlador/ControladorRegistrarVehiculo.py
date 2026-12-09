"""ControladorRegistrarVehiculo: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.cli.Controlador.ControladorGestionarClientes import ControladorGestionarClientes
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.ser.Modelo.Vehiculo import Vehiculo


class ControladorRegistrarVehiculo:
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
        self.gestionarClientes = gestionarClientes
        self.validarRol = validarRol

    def guardarVehiculo(self):
        raise NotImplementedError("Fase 8")

    def registrarVehiculo(self, placa):
        raise NotImplementedError("Fase 8")

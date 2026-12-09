"""ControladorRegistrarOrdenTrabajo: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.ser.Controlador.ControladorAsignarMecanico import ControladorAsignarMecanico
    from geartrace.ser.Controlador.ControladorRegistrarVehiculo import ControladorRegistrarVehiculo
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo
    from geartrace.ser.Modelo.Vehiculo import Vehiculo


class ControladorRegistrarOrdenTrabajo:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        asignarMecanico: ControladorAsignarMecanico | None = None,
        registrarVehiculo: ControladorRegistrarVehiculo | None = None,
        validarRol: ControladorValidarRol | None = None,
    ) -> None:
        self.vehiculo: Vehiculo | None = None
        self.ordenDeTrabajo: OrdenDeTrabajo | None = None
        self.asignarMecanico = asignarMecanico
        self.registrarVehiculo = registrarVehiculo
        self.validarRol = validarRol

    def buscarPlaca(self):
        raise NotImplementedError("Fase 3")

    def confirmarOrden(self):
        raise NotImplementedError("Fase 3")

    def validarDatosOrden(self):
        raise NotImplementedError("Fase 3")

    def generarCodigoOrden(self):
        raise NotImplementedError("Fase 3")

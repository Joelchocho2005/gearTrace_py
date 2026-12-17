"""ControladorConsultarHistorialVehiculo: clase del diagrama «SER - Vehículos y Servicio Técnico»."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.ser.Modelo.ActividadServicio import ActividadServicio
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.ser.Modelo.Diagnostico import Diagnostico
    from geartrace.ser.Modelo.OrdenDeTrabajo import OrdenDeTrabajo
    from geartrace.ser.Modelo.Vehiculo import Vehiculo


class ControladorConsultarHistorialVehiculo:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, validarRol: ControladorValidarRol | None = None) -> None:
        self.vehiculo: Vehiculo | None = None
        self.ordenDeTrabajo: OrdenDeTrabajo | None = None
        self.diagnostico: Diagnostico | None = None
        self.actividadServicio: ActividadServicio | None = None
        self.validarRol = validarRol

    def consultarHistorial(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def obtenerHistorial(self, placa):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def obtenerActividadesYRepuestos(self, codigoOrden):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

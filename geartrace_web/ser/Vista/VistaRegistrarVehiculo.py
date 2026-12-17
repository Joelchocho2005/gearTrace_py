"""VistaRegistrarVehiculo: clase del diagrama «SER - Vehículos y Servicio Técnico»."""
from __future__ import annotations


class VistaRegistrarVehiculo:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtPlaca = None
        self.txtMarca = None
        self.txtModelo = None
        self.txtAnio = None
        self.cmbClientePropietario = None

    def onGuardarVehiculoClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarVehiculoRegistrado(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

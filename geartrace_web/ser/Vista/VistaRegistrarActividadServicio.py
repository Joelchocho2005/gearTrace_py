"""VistaRegistrarActividadServicio: clase del diagrama «SER - Vehículos y Servicio Técnico»."""
from __future__ import annotations


class VistaRegistrarActividadServicio:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtCodigoOrden = None
        self.txtDescripcionActividad = None
        self.txtCodigoRepuesto = None
        self.txtCantidadRepuesto = None

    def onRegistrarActividadClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarActividadRegistrada(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

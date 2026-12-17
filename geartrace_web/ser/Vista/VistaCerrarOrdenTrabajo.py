"""VistaCerrarOrdenTrabajo: clase del diagrama «SER - Vehículos y Servicio Técnico»."""
from __future__ import annotations


class VistaCerrarOrdenTrabajo:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtCodigoOrden = None
        self.txtResumenFinalTrabajo = None

    def onCerrarOrdenClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarConfirmacionCierre(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

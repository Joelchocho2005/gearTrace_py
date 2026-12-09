"""VistaRegistrarActividadServicio: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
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
        raise NotImplementedError("Fase 8")

    def mostrarActividadRegistrada(self):
        raise NotImplementedError("Fase 8")

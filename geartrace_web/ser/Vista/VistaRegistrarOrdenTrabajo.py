"""VistaRegistrarOrdenTrabajo: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class VistaRegistrarOrdenTrabajo:
    """
    Módulo: Gestión de Vehículos y Servicio Técnico (SER)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtPlacaVehiculo = None
        self.txtKilometraje = None
        self.txtMotivoIngreso = None
        self.cmbMecanicoDisponible = None

    def onBuscarPlacaClick(self):
        raise NotImplementedError("Fase 4")

    def onConfirmarOrdenClick(self):
        raise NotImplementedError("Fase 4")

    def mostrarFichaOrdenCreada(self):
        raise NotImplementedError("Fase 4")

    def mostrarAlertaOrden(self):
        raise NotImplementedError("Fase 4")

    def mostrarDatosVehiculoYMecanicos(self):
        raise NotImplementedError("Fase 4")

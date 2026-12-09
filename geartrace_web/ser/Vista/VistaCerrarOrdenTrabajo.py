"""VistaCerrarOrdenTrabajo: clase del diagrama «SER - Vehículos y Servicio Técnico». Generado por herramientas/generar_esqueleto.py."""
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
        raise NotImplementedError("Fase 8")

    def mostrarConfirmacionCierre(self):
        raise NotImplementedError("Fase 8")

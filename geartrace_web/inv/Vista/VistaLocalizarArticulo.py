"""VistaLocalizarArticulo: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class VistaLocalizarArticulo:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtTerminoBusqueda = None
        self.lblUbicacionCaja = None
        self.lblStockDisponible = None

    def onLocalizarArticuloClick(self):
        raise NotImplementedError("Fase 4")

    def mostrarUbicacionExacta(self):
        raise NotImplementedError("Fase 4")

    def mostrarMensaje(self, texto):
        raise NotImplementedError("Fase 4")

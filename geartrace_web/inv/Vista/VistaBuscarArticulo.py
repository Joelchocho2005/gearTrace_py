"""VistaBuscarArticulo: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class VistaBuscarArticulo:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtCriterioBusqueda = None
        self.tablaResultadosBusqueda = None

    def onBuscarArticuloClick(self):
        raise NotImplementedError("Fase 8")

    def mostrarCoincidencias(self):
        raise NotImplementedError("Fase 8")

    def mostrarErrorBusqueda(self):
        raise NotImplementedError("Fase 8")

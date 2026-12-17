"""VistaBuscarArticulo: clase del diagrama «INV - Inventario y Almacén»."""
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
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarCoincidencias(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarErrorBusqueda(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

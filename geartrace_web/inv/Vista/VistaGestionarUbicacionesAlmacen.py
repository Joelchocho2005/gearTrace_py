"""VistaGestionarUbicacionesAlmacen: clase del diagrama «INV - Inventario y Almacén»."""
from __future__ import annotations


class VistaGestionarUbicacionesAlmacen:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtCodigoCaja = None
        self.txtEstante = None
        self.cmbArticuloAsignado = None

    def onAsignarUbicacionClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarMapaUbicaciones(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

"""VistaConsultarCatalogoProveedor: clase del diagrama «ABA - Proveedores y Abastecimiento»."""
from __future__ import annotations


class VistaConsultarCatalogoProveedor:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.cmbProveedor = None
        self.tablaCatalogoArticulos = None

    def onSeleccionarProveedorClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarCatalogoProveedor(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

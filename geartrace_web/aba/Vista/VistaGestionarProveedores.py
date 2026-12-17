"""VistaGestionarProveedores: clase del diagrama «ABA - Proveedores y Abastecimiento»."""
from __future__ import annotations


class VistaGestionarProveedores:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtRucProveedor = None
        self.txtRazonSocial = None
        self.txtContactoCorreo = None

    def onGuardarProveedorClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def onEliminarProveedorClick(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

    def mostrarListadoProveedores(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

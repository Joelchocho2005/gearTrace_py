"""VistaGestionarProveedores: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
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
        raise NotImplementedError("Fase 8")

    def onEliminarProveedorClick(self):
        raise NotImplementedError("Fase 8")

    def mostrarListadoProveedores(self):
        raise NotImplementedError("Fase 8")

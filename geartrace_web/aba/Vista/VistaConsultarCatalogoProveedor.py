"""VistaConsultarCatalogoProveedor: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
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
        raise NotImplementedError("Fase 8")

    def mostrarCatalogoProveedor(self):
        raise NotImplementedError("Fase 8")

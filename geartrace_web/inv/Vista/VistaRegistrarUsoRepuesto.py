"""VistaRegistrarUsoRepuesto: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class VistaRegistrarUsoRepuesto:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Vista
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.txtCodigoArticulo = None
        self.txtCantidadUsada = None

    def onRegistrarConsumoClick(self):
        raise NotImplementedError("Fase 8")

    def mostrarConsumoRegistrado(self):
        raise NotImplementedError("Fase 8")

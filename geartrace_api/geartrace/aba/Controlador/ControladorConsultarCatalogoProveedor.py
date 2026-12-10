"""ControladorConsultarCatalogoProveedor: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.inv.Controlador.ControladorConsultarInventario import ControladorConsultarInventario
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.aba.Modelo.Proveedor import Proveedor


class ControladorConsultarCatalogoProveedor:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        consultarInventario: ControladorConsultarInventario | None = None,
        validarRol: ControladorValidarRol | None = None,
    ) -> None:
        self.proveedor: Proveedor | None = None
        self.consultarInventario = consultarInventario
        self.validarRol = validarRol

    def seleccionarProveedor(self):
        raise NotImplementedError("Fase 8")

    def obtenerCatalogo(self, proveedor):
        """Artículos activos del catálogo del proveedor (asociación Proveedor → Articulo), por nombre."""
        self.proveedor = proveedor
        if proveedor is None:
            return []
        return sorted((a for a in proveedor.articulos if a.activo), key=lambda a: a.nombre)

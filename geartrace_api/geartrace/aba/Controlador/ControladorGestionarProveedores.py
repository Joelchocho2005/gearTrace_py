"""ControladorGestionarProveedores: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.aba.Modelo.Proveedor import Proveedor


class ControladorGestionarProveedores:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, validarRol: ControladorValidarRol | None = None) -> None:
        self.proveedor: Proveedor | None = None
        self.validarRol = validarRol

    def guardarProveedor(self):
        raise NotImplementedError("Fase 8")

    def eliminarProveedor(self):
        raise NotImplementedError("Fase 8")

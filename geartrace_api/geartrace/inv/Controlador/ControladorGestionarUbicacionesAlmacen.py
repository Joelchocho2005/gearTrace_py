"""ControladorGestionarUbicacionesAlmacen: clase del diagrama «INV - Inventario y Almacén»."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.inv.Modelo.Articulo import Articulo
    from geartrace.inv.Modelo.Caja import Caja
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol


class ControladorGestionarUbicacionesAlmacen:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, validarRol: ControladorValidarRol | None = None) -> None:
        self.caja: Caja | None = None
        self.articulo: Articulo | None = None
        self.validarRol = validarRol

    def asignarUbicacion(self):
        raise NotImplementedError("Fuera de los 4 casos de uso del grupo")

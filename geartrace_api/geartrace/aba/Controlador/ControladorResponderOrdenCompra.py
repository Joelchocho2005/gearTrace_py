"""ControladorResponderOrdenCompra: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.aba.Modelo.PedidoReposicion import PedidoReposicion


class ControladorResponderOrdenCompra:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, validarRol: ControladorValidarRol | None = None) -> None:
        self.pedidoReposicion: PedidoReposicion | None = None
        self.validarRol = validarRol

    def responderOrden(self):
        raise NotImplementedError("Fase 8")

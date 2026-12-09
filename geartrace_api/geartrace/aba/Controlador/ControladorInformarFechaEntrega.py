"""ControladorInformarFechaEntrega: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.aba.Controlador.ControladorResponderOrdenCompra import ControladorResponderOrdenCompra
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.aba.Modelo.PedidoReposicion import PedidoReposicion


class ControladorInformarFechaEntrega:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        responderOrdenCompra: ControladorResponderOrdenCompra | None = None,
        validarRol: ControladorValidarRol | None = None,
    ) -> None:
        self.pedidoReposicion: PedidoReposicion | None = None
        self.responderOrdenCompra = responderOrdenCompra
        self.validarRol = validarRol

    def informarFechaEntrega(self):
        raise NotImplementedError("Fase 8")

"""ControladorRegistrarRecepcionPedido: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.inv.Controlador.ControladorAjustarStockFisico import ControladorAjustarStockFisico
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.aba.Modelo.LineaPedido import LineaPedido
    from geartrace.aba.Modelo.PedidoReposicion import PedidoReposicion


class ControladorRegistrarRecepcionPedido:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        ajustarStockFisico: ControladorAjustarStockFisico | None = None,
        validarRol: ControladorValidarRol | None = None,
    ) -> None:
        self.pedidoReposicion: PedidoReposicion | None = None
        self.lineaPedido: LineaPedido | None = None
        self.ajustarStockFisico = ajustarStockFisico
        self.validarRol = validarRol

    def confirmarRecepcion(self):
        raise NotImplementedError("Fase 8")

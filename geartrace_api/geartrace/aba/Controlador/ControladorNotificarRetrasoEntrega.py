"""ControladorNotificarRetrasoEntrega: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.aba.Vista.OutBoundNotificacionRetraso import OutBoundNotificacionRetraso
    from geartrace.aba.Modelo.PedidoReposicion import PedidoReposicion


class ControladorNotificarRetrasoEntrega:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, notificacionRetraso: OutBoundNotificacionRetraso | None = None) -> None:
        self.pedidoReposicion: PedidoReposicion | None = None
        self.notificacionRetraso = notificacionRetraso

    def verificarPlazos(self, fecha):
        raise NotImplementedError("Fase 8")

    def notificarRetraso(self, codigoPedido):
        raise NotImplementedError("Fase 8")

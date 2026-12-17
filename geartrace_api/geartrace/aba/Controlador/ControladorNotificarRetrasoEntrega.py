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
        self.fechaVerificacion = None  # fecha del evento del Agente Tiempo, para contar los días de atraso

    def verificarPlazos(self, fecha, sesion):
        """Agente Tiempo (InBoundTemporizadorEntrega): pedidos «Generado» cuya fechaEntregaEstimada ya pasó.
        Notifica cada uno y devuelve sus códigos."""
        from sqlalchemy import select

        from geartrace.aba.Modelo.PedidoReposicion import ESTADO_GENERADO, PedidoReposicion

        vencidos = sesion.scalars(select(PedidoReposicion).where(
            PedidoReposicion.estado == ESTADO_GENERADO, PedidoReposicion.fechaEntregaEstimada.is_not(None),
            PedidoReposicion.fechaEntregaEstimada < fecha).order_by(PedidoReposicion.codigoPedido)).all()
        self.fechaVerificacion = fecha
        retrasados = []
        for pedido in vencidos:
            self.pedidoReposicion = pedido
            self.notificarRetraso(pedido.codigoPedido)
            retrasados.append(pedido.codigoPedido)
        return retrasados

    def notificarRetraso(self, codigoPedido):
        """OutBoundNotificacionRetraso.notificarRetrasoEntrega(codigoPedido, dias) con los días de atraso."""
        dias = None
        pedido = self.pedidoReposicion
        if pedido is not None and pedido.codigoPedido == codigoPedido and pedido.fechaEntregaEstimada:
            estimada = pedido.fechaEntregaEstimada
            if estimada.tzinfo is not None:
                from geartrace.nucleo_comun import configuracion

                estimada = estimada.astimezone(configuracion.ZONA_HORARIA).replace(tzinfo=None)
            dias = ((self.fechaVerificacion or estimada) - estimada).days
        return self.notificacionRetraso.notificarRetrasoEntrega(codigoPedido, dias)

"""OutBoundNotificacionRetraso: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

import logging


log = logging.getLogger("geartrace.alertas")

DESTINATARIO = "Bodeguero"


class OutBoundNotificacionRetraso:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Vista
    Estereotipo: «boundary»

    Alerta solo dentro de la aplicación (sin correo): hoy queda en el registro de la API (prefijo
    «geartrace.alertas»), dirigida al Bodeguero.
    """

    def __init__(self) -> None:
        self.codigoPedidoRetrasado = None
        self.diasRetraso = None
        self.destinatarioAlerta = None

    def notificarRetrasoEntrega(self, codigoPedido, dias):
        self.codigoPedidoRetrasado, self.diasRetraso, self.destinatarioAlerta = codigoPedido, dias, DESTINATARIO
        log.warning("Entrega retrasada: pedido %s con %s día(s) de atraso (para: %s)", codigoPedido, dias, DESTINATARIO)
        return {"codigoPedidoRetrasado": codigoPedido, "diasRetraso": dias, "destinatarioAlerta": DESTINATARIO}

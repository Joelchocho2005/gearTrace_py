"""OutBoundNotificacionRetraso: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class OutBoundNotificacionRetraso:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Vista
    Estereotipo: «boundary»
    """

    def __init__(self) -> None:
        self.codigoPedidoRetrasado = None
        self.diasRetraso = None
        self.destinatarioAlerta = None

    def notificarRetrasoEntrega(self, codigoPedido, dias):
        raise NotImplementedError("Fase 8")

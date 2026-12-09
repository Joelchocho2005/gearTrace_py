"""PedidoReposicion: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from datetime import date
from decimal import Decimal


class PedidoReposicion:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.codigoPedido: str | None = None
        self.fechaEmision: date | None = None
        self.fechaEntregaEstimada: date | None = None
        self.estado: str | None = None
        self.total: Decimal | None = None

    def calcularTotal(self):
        raise NotImplementedError("Fase 2")

    def tieneLineas(self):
        raise NotImplementedError("Fase 2")

    def emitir(self):
        raise NotImplementedError("Fase 2")

    def guardar(self):
        raise NotImplementedError("Fase 2")

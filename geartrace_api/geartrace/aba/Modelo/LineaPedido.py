"""LineaPedido: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from decimal import Decimal


class LineaPedido:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.codigoArticulo: str | None = None
        self.cantidad: int | None = None
        self.precioUnitario: Decimal | None = None
        self.subtotal: Decimal | None = None

    def sumarCantidad(self, cantidad):
        raise NotImplementedError("Fase 2")

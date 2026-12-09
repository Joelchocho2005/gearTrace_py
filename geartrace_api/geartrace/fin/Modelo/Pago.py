"""Pago: clase del diagrama «FIN - Facturación y Contabilidad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from datetime import date
from decimal import Decimal


class Pago:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.idPago: int | None = None
        self.monto: Decimal | None = None
        self.metodoPago: str | None = None
        self.fechaPago: date | None = None

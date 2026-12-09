"""Cargo: clase del diagrama «FIN - Facturación y Contabilidad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from decimal import Decimal


class Cargo:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.idCargo: int | None = None
        self.tipo: str | None = None
        self.concepto: str | None = None
        self.monto: Decimal | None = None
        self.codigoOrden: str | None = None

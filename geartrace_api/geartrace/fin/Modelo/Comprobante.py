"""Comprobante: clase del diagrama «FIN - Facturación y Contabilidad». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from datetime import date
from decimal import Decimal


class Comprobante:
    """
    Módulo: Gestión de Facturación y Contabilidad (FIN)
    Subpaquete: Modelo
    Estereotipo: sin estereotipo
    """

    def __init__(self) -> None:
        self.numeroComprobante: str | None = None
        self.fechaEmision: date | None = None
        self.total: Decimal | None = None
        self.estado: str | None = None
        self.numeroAutorizacion: str | None = None
        self.motivoAnulacion: str | None = None
        self.codigoOrden: str | None = None
        self.cedulaCliente: str | None = None

    def obtenerOrdenesFacturadas(self):
        raise NotImplementedError("Fase 2")

    def consolidarCargos(self, cargos):
        raise NotImplementedError("Fase 2")

    def guardar(self):
        raise NotImplementedError("Fase 2")

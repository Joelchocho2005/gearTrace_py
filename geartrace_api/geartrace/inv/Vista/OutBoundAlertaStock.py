"""OutBoundAlertaStock: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

import logging


log = logging.getLogger("geartrace.alertas")


class OutBoundAlertaStock:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Vista
    Estereotipo: «boundary»

    Las alertas son solo dentro de la aplicación (CLAUDE.md §3: sin correo). Hoy quedan en el registro de
    la API (Railway → Deploy Logs, prefijo «geartrace.alertas»); la pantalla VistaEmitirAlertaStockBajo
    las mostrará cuando se implemente su caso de uso.
    """

    def __init__(self) -> None:
        self.codigoArticuloCritico = None
        self.stockActual = None

    def notificarStockCritico(self, codigo, stock):
        self.codigoArticuloCritico, self.stockActual = codigo, stock
        log.warning("Inventario crítico: artículo %s con stock %s (en el mínimo o por debajo)", codigo, stock)
        return {"codigoArticuloCritico": codigo, "stockActual": stock}

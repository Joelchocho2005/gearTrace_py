"""ControladorEmitirAlertaStockBajo: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.inv.Modelo.Articulo import Articulo
    from geartrace.inv.Vista.OutBoundAlertaStock import OutBoundAlertaStock


class ControladorEmitirAlertaStockBajo:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, alertaStock: OutBoundAlertaStock | None = None) -> None:
        self.articulo: Articulo | None = None
        self.alertaStock = alertaStock

    def verificarStockMinimo(self, sesion):
        """Artículos con stockActual ≤ stockMinimo (Articulo.esStockBajo), ordenados por código."""
        from sqlalchemy import select

        from geartrace.inv.Modelo.Articulo import Articulo

        articulos = sesion.scalars(select(Articulo).where(Articulo.stockActual <= Articulo.stockMinimo)
                                   .order_by(Articulo.codigo)).all()
        return [a for a in articulos if a.esStockBajo()]

    def procesarVerificacionStock(self, fecha, sesion):
        """Agente Tiempo (InBoundTemporizadorStock), una vez al día: alerta por cada artículo crítico.
        Devuelve los códigos alertados."""
        alertados = []
        for articulo in self.verificarStockMinimo(sesion):
            self.articulo = articulo
            self.emitirAlerta(articulo.codigo)
            alertados.append(articulo.codigo)
        return alertados

    def emitirAlerta(self, codigoArticulo):
        """OutBoundAlertaStock.notificarStockCritico(codigo, stock) con el artículo en curso."""
        stock = self.articulo.stockActual if self.articulo is not None and self.articulo.codigo == codigoArticulo else None
        return self.alertaStock.notificarStockCritico(codigoArticulo, stock)

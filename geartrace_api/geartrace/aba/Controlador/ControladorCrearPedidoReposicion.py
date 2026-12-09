"""ControladorCrearPedidoReposicion: clase del diagrama «ABA - Proveedores y Abastecimiento». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.aba.Controlador.ControladorConsultarCatalogoProveedor import ControladorConsultarCatalogoProveedor
    from geartrace.inv.Controlador.ControladorConsultarInventario import ControladorConsultarInventario
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.aba.Modelo.LineaPedido import LineaPedido
    from geartrace.aba.Modelo.PedidoReposicion import PedidoReposicion
    from geartrace.aba.Modelo.Proveedor import Proveedor


class ControladorCrearPedidoReposicion:
    """
    Módulo: Gestión de Proveedores y Abastecimiento (ABA)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        consultarCatalogoProveedor: ControladorConsultarCatalogoProveedor | None = None,
        consultarInventario: ControladorConsultarInventario | None = None,
        validarRol: ControladorValidarRol | None = None,
    ) -> None:
        self.proveedor: Proveedor | None = None
        self.pedidoReposicion: PedidoReposicion | None = None
        self.lineaPedido: LineaPedido | None = None
        self.consultarCatalogoProveedor = consultarCatalogoProveedor
        self.consultarInventario = consultarInventario
        self.validarRol = validarRol

    def agregarArticulo(self):
        raise NotImplementedError("Fase 3")

    def confirmarEmitirPedido(self):
        raise NotImplementedError("Fase 3")

    def seleccionarProveedor(self):
        raise NotImplementedError("Fase 3")

    def validarCantidad(self, cantidad):
        raise NotImplementedError("Fase 3")

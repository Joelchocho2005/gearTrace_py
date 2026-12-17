"""DataTypes de entrada (`datos`) de ABA. Infraestructura, no son clases del diagrama."""
from __future__ import annotations

from geartrace.nucleo_comun.entradas import EntradaConUsuario


class EntradaSeleccionarProveedor(EntradaConUsuario):
    """VistaCrearPedidoReposicion.cmbProveedorDestinatario (RUC del proveedor)."""

    cmbProveedorDestinatario: str = ""


class EntradaAgregarArticulo(EntradaConUsuario):
    """cmbArticuloCatalogo y txtCantidadSolicitada. La cantidad llega tal cual la escribió el usuario
    (texto o número) para que validarCantidad decida (ALT 3.1)."""

    codigoPedido: str = ""
    cmbArticuloCatalogo: str = ""
    txtCantidadSolicitada: str | int | float | None = None


class EntradaConfirmarEmitirPedido(EntradaConUsuario):
    codigoPedido: str = ""


class EntradaGenerarPdf(EntradaConUsuario):
    """Solo el usuario autenticado: ControladorCrearPedidoReposicion.generarPdf(pedido) valida su rol."""


class EntradaSeleccionarProveedorCatalogo(EntradaConUsuario):
    """VistaConsultarCatalogoProveedor.cmbProveedor (RUC; vacío = solo la lista de proveedores)."""

    cmbProveedor: str = ""

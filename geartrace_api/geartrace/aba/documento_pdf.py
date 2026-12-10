"""PDF imprimible del pedido de reposición (CU-ABA-05, RNF-COM-01: ≤ 3 s, legible sin instalar nada).

Infraestructura de presentación, no es una clase ni una operación del diagrama (el diagrama de
ABA no dibuja una operación para el PDF; PENDIENTES.md, fase 3). Solo da formato a un pedido ya
emitido; la autorización la hace ControladorValidarRol con el mismo permiso del CU.
"""
from __future__ import annotations

from geartrace.aba.Modelo.PedidoReposicion import ESTADO_BORRADOR, PedidoReposicion
from geartrace.nucleo_comun.documentos_pdf import generar_pdf, html_documento
from geartrace.seg import permisos
from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol


def pdf_pedido(codigoPedido: str, usuario, sesion) -> bytes | None:
    """Bytes del PDF, o None si el pedido no existe o sigue en borrador."""
    ControladorValidarRol().validarRol(usuario, permisos.CREAR_PEDIDO_REPOSICION)
    pedido = sesion.get(PedidoReposicion, codigoPedido)
    if pedido is None or pedido.estado == ESTADO_BORRADOR:
        return None
    fecha = pedido.fechaEmision.strftime("%d/%m/%Y %H:%M") if pedido.fechaEmision else ""
    html = html_documento(
        titulo=f"Pedido de reposición {pedido.codigoPedido}",
        datos=[("Proveedor", f"{pedido.proveedor.razonSocial} (RUC {pedido.proveedor.ruc})"),
               ("Fecha de emisión", fecha), ("Estado", pedido.estado or "")],
        columnas=["Código", "Artículo", "Cantidad", "Precio unitario", "Subtotal"],
        filas=[[l.codigoArticulo, l.articulo.nombre if l.articulo else "", str(l.cantidad),
                f"$ {l.precioUnitario}", f"$ {l.subtotal}"] for l in pedido.lineasPedido],
        total=f"$ {pedido.total}",
    )
    return generar_pdf(html)

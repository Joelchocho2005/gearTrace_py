"""Rutas del front de ABA (infraestructura): leen el formulario, arman la Vista y llaman a su on...Click()."""
from __future__ import annotations

from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse, Response

from aba.Vista.VistaCrearPedidoReposicion import PLANTILLA as PLANTILLA_PEDIDO
from aba.Vista.VistaCrearPedidoReposicion import VistaCrearPedidoReposicion
from nucleo_web import cliente_api, sesion_web
from nucleo_web.plantillas import pagina
from nucleo_web.respuesta import DatosFormulario

router = APIRouter(prefix="/aba")
RUTA_PEDIDO = "/aba/crear-pedido-reposicion"


@router.get("/crear-pedido-reposicion", response_class=HTMLResponse)
def pagina_crear_pedido(request: Request):
    """Pantalla inicial: la lista de proveedores activos sale de
    ControladorConsultarCatalogoProveedor.seleccionarProveedor() (GET /aba/proveedores)."""
    sesion_web.exigir_opcion(request, RUTA_PEDIDO)
    respuesta = cliente_api.llamar("GET", "/aba/proveedores")
    return pagina(request, PLANTILLA_PEDIDO, titulo="Crear pedido de reposición", vista=VistaCrearPedidoReposicion(),
                  proveedores=respuesta.get("proveedores") or [], texto=None if respuesta.vista else respuesta.texto)


@router.post("/crear-pedido-reposicion/seleccionar-proveedor", response_class=HTMLResponse)
def seleccionar_proveedor(request: Request, cmbProveedorDestinatario: str = Form("")):
    sesion_web.exigir_opcion(request, RUTA_PEDIDO)
    vista = VistaCrearPedidoReposicion()
    vista.cmbProveedorDestinatario = cmbProveedorDestinatario
    return vista.onSeleccionarProveedorClick()


@router.post("/crear-pedido-reposicion/agregar-articulo", response_class=HTMLResponse)
def agregar_articulo(request: Request, codigoPedido: str = Form(""), cmbArticuloCatalogo: str = Form(""),
                     txtCantidadSolicitada: str = Form("")):
    sesion_web.exigir_opcion(request, RUTA_PEDIDO)
    vista = VistaCrearPedidoReposicion()
    vista.cmbArticuloCatalogo, vista.txtCantidadSolicitada = cmbArticuloCatalogo, txtCantidadSolicitada
    return vista.onAgregarArticuloClick(DatosFormulario(codigoPedido=codigoPedido))


@router.post("/crear-pedido-reposicion/confirmar-emitir-pedido", response_class=HTMLResponse)
def confirmar_emitir_pedido(request: Request, codigoPedido: str = Form("")):
    sesion_web.exigir_opcion(request, RUTA_PEDIDO)
    return VistaCrearPedidoReposicion().onConfirmarEmitirPedidoClick(DatosFormulario(codigoPedido=codigoPedido))


@router.get("/pedidos/{codigoPedido}/pdf")
def pdf_pedido(request: Request, codigoPedido: str):
    """PDF imprimible del pedido emitido: se pide a la API con el token de la sesión y se reenvía."""
    sesion_web.exigir_opcion(request, RUTA_PEDIDO)
    r = cliente_api.descargar(f"/aba/pedidos/{codigoPedido}/pdf")
    if r is None or r.status_code != 200:
        return HTMLResponse("No se pudo obtener el PDF del pedido.", status_code=502 if r is None else r.status_code)
    return Response(r.content, media_type="application/pdf",
                    headers={"Content-Disposition": f'inline; filename="{codigoPedido}.pdf"'})

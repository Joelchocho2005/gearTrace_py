"""Rutas REST de ABA. Solo arman el Controlador e invocan la operación del diagrama (sin reglas de negocio)."""
from __future__ import annotations

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse, Response
from sqlalchemy.orm import Session

from geartrace.aba.Controlador.ControladorConsultarCatalogoProveedor import ControladorConsultarCatalogoProveedor
from geartrace.aba.Controlador.ControladorCrearPedidoReposicion import ControladorCrearPedidoReposicion
from geartrace.aba.entradas import (EntradaAgregarArticulo, EntradaConfirmarEmitirPedido, EntradaGenerarPdf,
                                    EntradaSeleccionarProveedor, EntradaSeleccionarProveedorCatalogo)
from geartrace.inv.Controlador.ControladorConsultarInventario import ControladorConsultarInventario
from geartrace.nucleo_comun.base_datos import obtenerSesion
from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
from geartrace.seg.sesion_actual import usuario_actual

router = APIRouter(prefix="/aba", tags=["ABA · Proveedores y Abastecimiento"])


def crear_controlador_crear_pedido() -> ControladorCrearPedidoReposicion:
    return ControladorCrearPedidoReposicion(
        consultarCatalogoProveedor=ControladorConsultarCatalogoProveedor(
            consultarInventario=ControladorConsultarInventario(validarRol=ControladorValidarRol()),
            validarRol=ControladorValidarRol()),
        consultarInventario=ControladorConsultarInventario(validarRol=ControladorValidarRol()),
        validarRol=ControladorValidarRol(),
    )


def crear_controlador_consultar_catalogo() -> ControladorConsultarCatalogoProveedor:
    return ControladorConsultarCatalogoProveedor(
        consultarInventario=ControladorConsultarInventario(validarRol=ControladorValidarRol()),
        validarRol=ControladorValidarRol())


@router.get("/proveedores")
def ruta_seleccionar_proveedor_catalogo(cmbProveedor: str = "", usuario=Depends(usuario_actual),
                                        sesion: Session = Depends(obtenerSesion),
                                        controlador: ControladorConsultarCatalogoProveedor = Depends(
                                            crear_controlador_consultar_catalogo)):
    """Lista de proveedores activos (y catálogo si llega cmbProveedor) → ControladorConsultarCatalogoProveedor.seleccionarProveedor()."""
    datos = EntradaSeleccionarProveedorCatalogo(cmbProveedor=cmbProveedor)
    datos.usuario = usuario
    return controlador.seleccionarProveedor(datos, sesion)


@router.post("/pedidos")
def ruta_seleccionar_proveedor(datos: EntradaSeleccionarProveedor, usuario=Depends(usuario_actual),
                               sesion: Session = Depends(obtenerSesion),
                               controlador: ControladorCrearPedidoReposicion = Depends(crear_controlador_crear_pedido)):
    """VistaCrearPedidoReposicion.onSeleccionarProveedorClick() → seleccionarProveedor()."""
    datos.usuario = usuario
    return controlador.seleccionarProveedor(datos, sesion)


@router.post("/pedidos/{codigoPedido}/lineas")
def ruta_agregar_articulo(codigoPedido: str, datos: EntradaAgregarArticulo, usuario=Depends(usuario_actual),
                          sesion: Session = Depends(obtenerSesion),
                          controlador: ControladorCrearPedidoReposicion = Depends(crear_controlador_crear_pedido)):
    """VistaCrearPedidoReposicion.onAgregarArticuloClick() → agregarArticulo()."""
    datos.codigoPedido, datos.usuario = codigoPedido, usuario
    return controlador.agregarArticulo(datos, sesion)


@router.post("/pedidos/{codigoPedido}/emitir")
def ruta_confirmar_emitir_pedido(codigoPedido: str, usuario=Depends(usuario_actual),
                                 sesion: Session = Depends(obtenerSesion),
                                 controlador: ControladorCrearPedidoReposicion = Depends(crear_controlador_crear_pedido)):
    """VistaCrearPedidoReposicion.onConfirmarEmitirPedidoClick() → confirmarEmitirPedido()."""
    return controlador.confirmarEmitirPedido(EntradaConfirmarEmitirPedido(codigoPedido=codigoPedido, usuario=usuario),
                                             sesion)


@router.get("/pedidos/{codigoPedido}/pdf")
def ruta_pdf_pedido(codigoPedido: str, usuario=Depends(usuario_actual), sesion: Session = Depends(obtenerSesion),
                    controlador: ControladorCrearPedidoReposicion = Depends(crear_controlador_crear_pedido)):
    """Botón «Imprimir PDF» del resumen → ControladorCrearPedidoReposicion.generarPdf(pedido)."""
    pdf = controlador.generarPdf(codigoPedido, EntradaGenerarPdf(usuario=usuario), sesion)
    if pdf is None:
        return JSONResponse({"vista": "mostrarAlertaPedido", "texto": "El pedido no existe o no ha sido emitido."},
                            status_code=404)
    return Response(pdf, media_type="application/pdf",
                    headers={"Content-Disposition": f'inline; filename="{codigoPedido}.pdf"'})

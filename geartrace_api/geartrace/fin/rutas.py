"""Rutas REST de FIN. Solo arman el Controlador e invocan la operación del diagrama (sin reglas de negocio)."""
from __future__ import annotations

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse, Response
from sqlalchemy.orm import Session

from geartrace.cli.Controlador.ControladorGestionarClientes import ControladorGestionarClientes
from geartrace.cli.Controlador.ControladorNotificacionesServicio import ControladorNotificacionesServicio
from geartrace.fin.Controlador.ControladorConsultarComprobantes import ControladorConsultarComprobantes
from geartrace.fin.Controlador.ControladorEmitirFacturaInterna import ControladorEmitirFacturaInterna
from geartrace.fin.Controlador.ControladorGenerarCargoRepuesto import ControladorGenerarCargoRepuesto
from geartrace.fin.Controlador.ControladorGenerarCargoServicio import ControladorGenerarCargoServicio
from geartrace.fin.entradas import (EntradaConsultarComprobantes, EntradaGenerarPdf, EntradaOrdenSeleccionada,
                                    EntradaSolicitarOrdenesPendientes)
from geartrace.fin.Vista.OutBoundFacturacionElectronica import OutBoundFacturacionElectronica
from geartrace.nucleo_comun.base_datos import obtenerSesion
from geartrace.seg.Controlador.ControladorAuditoria import ControladorAuditoria
from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
from geartrace.ser.Controlador.ControladorConsultarAvanceServicio import ControladorConsultarAvanceServicio
from geartrace.ser.Controlador.ControladorConsultarHistorialVehiculo import ControladorConsultarHistorialVehiculo
from geartrace.seg.sesion_actual import usuario_actual

router = APIRouter(prefix="/fin", tags=["FIN · Facturación y Contabilidad"])


def crear_controlador_emitir_factura() -> ControladorEmitirFacturaInterna:
    historial = ControladorConsultarHistorialVehiculo(validarRol=ControladorValidarRol())
    return ControladorEmitirFacturaInterna(
        facturacionElectronica=OutBoundFacturacionElectronica(),
        generarCargoServicio=ControladorGenerarCargoServicio(validarRol=ControladorValidarRol(),
                                                             consultarHistorialVehiculo=historial),
        generarCargoRepuesto=ControladorGenerarCargoRepuesto(validarRol=ControladorValidarRol(),
                                                             consultarHistorialVehiculo=historial),
        consultarAvanceServicio=ControladorConsultarAvanceServicio(validarRol=ControladorValidarRol()),
        consultarHistorialVehiculo=historial,
        gestionarClientes=ControladorGestionarClientes(validarRol=ControladorValidarRol()),
        validarRol=ControladorValidarRol(),
        auditoria=ControladorAuditoria(),
        notificacionesServicio=ControladorNotificacionesServicio(validarRol=ControladorValidarRol()),
    )


@router.get("/ordenes-pendientes")
def ruta_solicitar_ordenes_pendientes(usuario=Depends(usuario_actual), sesion: Session = Depends(obtenerSesion),
                                      controlador: ControladorEmitirFacturaInterna = Depends(crear_controlador_emitir_factura)):
    """VistaEmitirFacturaInterna.onSolicitarOrdenesPendientesClick() → solicitarOrdenesPendientes()."""
    return controlador.solicitarOrdenesPendientes(EntradaSolicitarOrdenesPendientes(usuario=usuario), sesion)


@router.post("/ordenes-pendientes/seleccion")
def ruta_seleccionar_orden(datos: EntradaOrdenSeleccionada, usuario=Depends(usuario_actual),
                           sesion: Session = Depends(obtenerSesion),
                           controlador: ControladorEmitirFacturaInterna = Depends(crear_controlador_emitir_factura)):
    """VistaEmitirFacturaInterna.onSeleccionarOrdenClick() → seleccionarOrden()."""
    datos.usuario = usuario
    return controlador.seleccionarOrden(datos, sesion)


@router.post("/comprobantes")
def ruta_emitir_comprobante(datos: EntradaOrdenSeleccionada, usuario=Depends(usuario_actual),
                            sesion: Session = Depends(obtenerSesion),
                            controlador: ControladorEmitirFacturaInterna = Depends(crear_controlador_emitir_factura)):
    """VistaEmitirFacturaInterna.onEmitirComprobanteClick() → emitirComprobante()."""
    datos.usuario = usuario
    return controlador.emitirComprobante(datos, sesion)


@router.get("/comprobantes/{numeroComprobante}/pdf")
def ruta_generar_pdf(numeroComprobante: str, usuario=Depends(usuario_actual), sesion: Session = Depends(obtenerSesion),
                     controlador: ControladorEmitirFacturaInterna = Depends(crear_controlador_emitir_factura)):
    """Botón «Descargar PDF» → ControladorEmitirFacturaInterna.generarPdf(comprobante)."""
    pdf = controlador.generarPdf(numeroComprobante, EntradaGenerarPdf(usuario=usuario), sesion)
    if pdf is None:
        return JSONResponse({"vista": "mostrarAlertaFacturacion", "texto": "El comprobante no existe."},
                            status_code=404)
    return Response(pdf, media_type="application/pdf",
                    headers={"Content-Disposition": f'inline; filename="{numeroComprobante}.pdf"'})


def crear_controlador_consultar_comprobantes() -> ControladorConsultarComprobantes:
    return ControladorConsultarComprobantes(
        gestionarClientes=ControladorGestionarClientes(validarRol=ControladorValidarRol()),
        validarRol=ControladorValidarRol())


@router.get("/comprobantes")
def ruta_consultar_comprobantes(txtFiltroClienteOEstado: str = "", usuario=Depends(usuario_actual),
                                sesion: Session = Depends(obtenerSesion),
                                controlador: ControladorConsultarComprobantes = Depends(
                                    crear_controlador_consultar_comprobantes)):
    """VistaConsultarComprobantes.onConsultarComprobantesClick() → consultarComprobantes()."""
    datos = EntradaConsultarComprobantes(txtFiltroClienteOEstado=txtFiltroClienteOEstado)
    datos.usuario = usuario
    return controlador.consultarComprobantes(datos, sesion)


@router.get("/comprobantes/{numeroComprobante}")
def ruta_obtener_comprobante(numeroComprobante: str, usuario=Depends(usuario_actual),
                             sesion: Session = Depends(obtenerSesion),
                             controlador: ControladorConsultarComprobantes = Depends(
                                 crear_controlador_consultar_comprobantes)):
    """Detalle de un comprobante → ControladorConsultarComprobantes.obtenerComprobante(numero)."""
    return controlador.obtenerComprobante(numeroComprobante, EntradaConsultarComprobantes(usuario=usuario), sesion)

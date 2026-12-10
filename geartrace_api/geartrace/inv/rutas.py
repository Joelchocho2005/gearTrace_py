"""Rutas REST de INV. Solo arman el Controlador e invocan la operación del diagrama (sin reglas de negocio)."""
from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from geartrace.inv.Controlador.ControladorActivarIndicadorLed import ControladorActivarIndicadorLed
from geartrace.inv.Controlador.ControladorBuscarArticulo import ControladorBuscarArticulo
from geartrace.inv.Controlador.ControladorLocalizarArticulo import ControladorLocalizarArticulo
from geartrace.inv.entradas import EntradaLocalizarArticulo
from geartrace.inv.Vista.OutBoundInterpreteVoz import OutBoundInterpreteVoz
from geartrace.inv.Vista.OutBoundTiraLed import OutBoundTiraLed
from geartrace.nucleo_comun.autenticacion import usuario_actual
from geartrace.nucleo_comun.base_datos import obtenerSesion
from geartrace.seg.Controlador.ControladorAuditoria import ControladorAuditoria
from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol

router = APIRouter(prefix="/inv", tags=["INV · Inventario y Almacén"])


def crear_tira_led() -> OutBoundTiraLed:
    """La tira real llega en la fase 5; las pruebas la reemplazan por un doble."""
    return OutBoundTiraLed()


def crear_controlador_localizar_articulo(tiraLed: OutBoundTiraLed = Depends(crear_tira_led)):
    return ControladorLocalizarArticulo(
        interpreteVoz=OutBoundInterpreteVoz(),
        buscarArticulo=ControladorBuscarArticulo(),
        activarIndicadorLed=ControladorActivarIndicadorLed(tiraLed=tiraLed),
        validarRol=ControladorValidarRol(),
        auditoria=ControladorAuditoria(),
    )


@router.post("/articulos/localizar")
def ruta_localizar_articulo(datos: EntradaLocalizarArticulo, usuario=Depends(usuario_actual),
                            sesion: Session = Depends(obtenerSesion),
                            controlador: ControladorLocalizarArticulo = Depends(crear_controlador_localizar_articulo)):
    """VistaLocalizarArticulo.onLocalizarArticuloClick() → ControladorLocalizarArticulo.localizarArticulo()."""
    datos.usuario = usuario
    return controlador.localizarArticulo(datos, sesion)

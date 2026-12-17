"""Rutas REST de SEG. Solo arman el Controlador e invocan la operación del diagrama (sin reglas de negocio)."""
from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from geartrace.nucleo_comun.autenticacion import token_actual
from geartrace.nucleo_comun.base_datos import obtenerSesion
from geartrace.seg.Controlador.ControladorAuditoria import ControladorAuditoria
from geartrace.seg.Controlador.ControladorCerrarSesion import ControladorCerrarSesion
from geartrace.seg.Controlador.ControladorIniciarSesion import ControladorIniciarSesion
from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
from geartrace.seg.entradas import EntradaCerrarSesion, EntradaIniciarSesion
from geartrace.seg.sesion_actual import usuario_actual

router = APIRouter(prefix="/seg", tags=["SEG · Usuarios y Seguridad"])


def crear_controlador_iniciar_sesion() -> ControladorIniciarSesion:
    return ControladorIniciarSesion(validarRol=ControladorValidarRol(), auditoria=ControladorAuditoria())


def crear_controlador_cerrar_sesion() -> ControladorCerrarSesion:
    return ControladorCerrarSesion(auditoria=ControladorAuditoria())


@router.post("/sesion")
def ruta_iniciar_sesion(datos: EntradaIniciarSesion, sesion: Session = Depends(obtenerSesion),
                        controlador: ControladorIniciarSesion = Depends(crear_controlador_iniciar_sesion)):
    """VistaIniciarSesion.onIniciarSesionClick() → ControladorIniciarSesion.iniciarSesion()."""
    return controlador.iniciarSesion(datos, sesion)


@router.delete("/sesion")
def ruta_cerrar_sesion(token: str = Depends(token_actual), usuario=Depends(usuario_actual),
                       sesion: Session = Depends(obtenerSesion),
                       controlador: ControladorCerrarSesion = Depends(crear_controlador_cerrar_sesion)):
    """VistaCerrarSesion.onCerrarSesionClick() → ControladorCerrarSesion.cerrarSesion()."""
    return controlador.cerrarSesion(EntradaCerrarSesion(token=token, usuario=usuario), sesion)

"""Rutas REST de SER. Solo arman el Controlador e invocan la operación del diagrama (sin reglas de negocio)."""
from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from geartrace.nucleo_comun.autenticacion import usuario_actual
from geartrace.nucleo_comun.base_datos import obtenerSesion
from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
from geartrace.ser.Controlador.ControladorAsignarMecanico import ControladorAsignarMecanico
from geartrace.ser.Controlador.ControladorRegistrarOrdenTrabajo import ControladorRegistrarOrdenTrabajo
from geartrace.ser.Controlador.ControladorRegistrarVehiculo import ControladorRegistrarVehiculo
from geartrace.ser.entradas import EntradaBuscarPlaca, EntradaConfirmarOrden

router = APIRouter(prefix="/ser", tags=["SER · Vehículos y Servicio Técnico"])


def crear_controlador_registrar_orden() -> ControladorRegistrarOrdenTrabajo:
    return ControladorRegistrarOrdenTrabajo(
        asignarMecanico=ControladorAsignarMecanico(validarRol=ControladorValidarRol()),
        registrarVehiculo=ControladorRegistrarVehiculo(validarRol=ControladorValidarRol()),
        validarRol=ControladorValidarRol(),
    )


@router.post("/ordenes/buscar-placa")
def ruta_buscar_placa(datos: EntradaBuscarPlaca, usuario=Depends(usuario_actual),
                      sesion: Session = Depends(obtenerSesion),
                      controlador: ControladorRegistrarOrdenTrabajo = Depends(crear_controlador_registrar_orden)):
    """VistaRegistrarOrdenTrabajo.onBuscarPlacaClick() → ControladorRegistrarOrdenTrabajo.buscarPlaca()."""
    datos.usuario = usuario
    return controlador.buscarPlaca(datos, sesion)


@router.post("/ordenes")
def ruta_confirmar_orden(datos: EntradaConfirmarOrden, usuario=Depends(usuario_actual),
                         sesion: Session = Depends(obtenerSesion),
                         controlador: ControladorRegistrarOrdenTrabajo = Depends(crear_controlador_registrar_orden)):
    """VistaRegistrarOrdenTrabajo.onConfirmarOrdenClick() → ControladorRegistrarOrdenTrabajo.confirmarOrden()."""
    datos.usuario = usuario
    return controlador.confirmarOrden(datos, sesion)

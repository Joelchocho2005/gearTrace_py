"""Rutas REST de INV. Solo arman el Controlador e invocan la operación del diagrama (sin reglas de negocio)."""
from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from geartrace.inv import ensamblado, estado_led
from geartrace.inv.Controlador.ControladorApagarIndicadorLed import ControladorApagarIndicadorLed
from geartrace.inv.Controlador.ControladorLocalizarArticulo import ControladorLocalizarArticulo
from geartrace.inv.entradas import EntradaConfirmarRetiro, EntradaLocalizarArticulo
from geartrace.inv.Vista.OutBoundTiraLed import OutBoundTiraLed
from geartrace.nucleo_comun.autenticacion import usuario_actual
from geartrace.nucleo_comun.base_datos import obtenerSesion

router = APIRouter(prefix="/inv", tags=["INV · Inventario y Almacén"])


def crear_tira_led() -> OutBoundTiraLed:
    """OutBoundTiraLed hacia LED_URL; las pruebas la reemplazan por un doble."""
    return ensamblado.crear_tira_led()


def crear_controlador_localizar_articulo(tiraLed: OutBoundTiraLed = Depends(crear_tira_led)):
    return ensamblado.crear_controlador_localizar_articulo(tiraLed=tiraLed)


def crear_controlador_apagar_indicador(tiraLed: OutBoundTiraLed = Depends(crear_tira_led)):
    return ensamblado.crear_controlador_apagar_indicador(tiraLed=tiraLed)


@router.post("/articulos/localizar")
def ruta_localizar_articulo(datos: EntradaLocalizarArticulo, usuario=Depends(usuario_actual),
                            sesion: Session = Depends(obtenerSesion),
                            controlador: ControladorLocalizarArticulo = Depends(crear_controlador_localizar_articulo)):
    """VistaLocalizarArticulo.onLocalizarArticuloClick() → ControladorLocalizarArticulo.localizarArticulo()."""
    datos.usuario = usuario
    return controlador.localizarArticulo(datos, sesion)


@router.post("/indicadores/{indiceLed}/confirmar-retiro")
def ruta_confirmar_retiro(indiceLed: int, usuario=Depends(usuario_actual), sesion: Session = Depends(obtenerSesion),
                          controlador: ControladorApagarIndicadorLed = Depends(crear_controlador_apagar_indicador)):
    """VistaApagarIndicadorLed.onConfirmarRetiroClick() → ControladorApagarIndicadorLed.confirmarRetiro()."""
    return controlador.confirmarRetiro(EntradaConfirmarRetiro(indiceLed=indiceLed, usuario=usuario), sesion)


def obtener_estado_led() -> dict:
    """Estado del servicio LED (infraestructura, inv/estado_led.py); las pruebas lo reemplazan."""
    return estado_led.consultar_estado_led()


@router.get("/led/estado")
def ruta_estado_led(usuario=Depends(usuario_actual), estado: dict = Depends(obtener_estado_led)):
    """Barra superior de las pantallas de INV: ¿la Raspberry Pi está conectada? Solo exige sesión iniciada."""
    return estado

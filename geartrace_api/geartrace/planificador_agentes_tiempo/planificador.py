"""Planificador de Agentes Tiempo (componente del diagrama, ofrece ITemporizador). Infraestructura.

Tareas asyncio que arranca el `lifespan` de la API (main.py), sin librerías nuevas:
- apagado_led (activa): cada INTERVALO_LED_SEG revisa los IndicadorLED encendidos y, cuando vence su
  tiempoLimite (segundos), contado desde IndicadorLED.fechaEncendido, dispara
  InBoundTemporizadorLed.recibirEventoTiempoCumplido(indice). Si el apagado falla (servicio LED caído),
  reintenta en REINTENTO_SEG. Como la fecha está en la base, un reinicio de la API no alarga el plazo.
- verificacion_stock y verificacion_entregas (activas): al arrancar y luego una vez al día disparan
  InBoundTemporizadorStock.recibirEventoVerificacionStock(fecha) (alerta de inventario crítico) e
  InBoundTemporizadorEntrega.recibirEventoVerificacionPlazo(fecha) (pedidos «Generado» con la entrega
  estimada vencida). Las alertas quedan en el registro «geartrace.alertas» (solo dentro de la app).
El trabajo con la base corre en un hilo (asyncio.to_thread) para no bloquear la API.
"""
from __future__ import annotations

import asyncio
import logging
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import Awaitable, Callable

from sqlalchemy import select

from geartrace.nucleo_comun import configuracion

log = logging.getLogger("geartrace.planificador")

INTERVALO_LED_SEG = 2.0
REINTENTO_SEG = 10.0
INTERVALO_DIARIO_SEG = 24 * 60 * 60


@dataclass
class EstadoLeds:
    """Lo que el Planificador recuerda entre ciclos: el próximo reintento de los apagados fallidos y, para
    los LED encendidos sin fechaEncendido (encendidos antes de la migración 0006), cuándo los vio."""

    reintentos: dict[int, datetime] = field(default_factory=dict)
    vistos: dict[int, datetime] = field(default_factory=dict)


def _hora_local(fecha: datetime) -> datetime:
    """PostgreSQL devuelve timestamptz con zona; se pasa a hora local del taller sin zona (configuracion.ahora)."""
    if fecha.tzinfo is not None:
        fecha = fecha.astimezone(configuracion.ZONA_HORARIA).replace(tzinfo=None)
    return fecha


def revisar_leds(sesion, ahora: datetime, estado: EstadoLeds) -> list[int]:
    """Un ciclo de apagado automático. Devuelve los índices a los que se les disparó el evento.

    Vence cuando ahora ≥ IndicadorLED.fechaEncendido + tiempoLimite (segundos). Si el apagado falla,
    se reintenta a los REINTENTO_SEG.
    """
    from geartrace.inv.Modelo.IndicadorLED import IndicadorLED
    from geartrace.inv.Vista.InBoundTemporizadorLed import InBoundTemporizadorLed

    encendidos = {i.indiceLed: i for i in sesion.scalars(select(IndicadorLED).where(IndicadorLED.encendido.is_(True)))}
    for recuerdo in (estado.reintentos, estado.vistos):
        for indice in [i for i in recuerdo if i not in encendidos]:  # lo apagó el usuario u otro proceso
            del recuerdo[indice]
    disparados = []
    for indice, indicador in encendidos.items():
        inicio = (_hora_local(indicador.fechaEncendido) if indicador.fechaEncendido
                  else estado.vistos.setdefault(indice, ahora))
        vence = max(inicio + timedelta(seconds=indicador.tiempoLimite or 0), estado.reintentos.get(indice, inicio))
        if ahora < vence:
            continue
        temporizador = InBoundTemporizadorLed()
        temporizador.tiempoTranscurrido = round((ahora - inicio).total_seconds())
        apagado = temporizador.recibirEventoTiempoCumplido(indice, sesion)
        disparados.append(indice)
        if apagado:
            estado.reintentos.pop(indice, None)
            estado.vistos.pop(indice, None)
        else:
            estado.reintentos[indice] = ahora + timedelta(seconds=REINTENTO_SEG)
            log.warning("No se pudo apagar el LED %s; se reintenta en %s s", indice, REINTENTO_SEG)
    return disparados


async def _repetir(nombre: str, intervalo: float, ciclo: Callable[[], None], detener: asyncio.Event) -> None:
    while not detener.is_set():
        try:
            await asyncio.to_thread(ciclo)
        except Exception:  # un ciclo fallido (p. ej. base caída) no detiene al Planificador
            log.exception("Falló el ciclo de %s", nombre)
        try:
            await asyncio.wait_for(detener.wait(), timeout=intervalo)
        except TimeoutError:
            pass


def _con_sesion(trabajo: Callable) -> Callable[[], None]:
    def ciclo() -> None:
        from geartrace.nucleo_comun.base_datos import FabricaSesion, obtenerMotor

        obtenerMotor()
        with FabricaSesion() as sesion:
            trabajo(sesion)
    return ciclo


def _apagado_led(detener: asyncio.Event) -> Awaitable[None]:
    estado = EstadoLeds()
    return _repetir("apagado_led", INTERVALO_LED_SEG,
                    _con_sesion(lambda sesion: revisar_leds(sesion, configuracion.ahora(), estado)), detener)


def _verificacion_stock(detener: asyncio.Event) -> Awaitable[None]:
    def trabajo(sesion) -> None:
        from geartrace.inv.Vista.InBoundTemporizadorStock import InBoundTemporizadorStock

        InBoundTemporizadorStock().recibirEventoVerificacionStock(configuracion.ahora(), sesion)
    return _repetir("verificacion_stock", INTERVALO_DIARIO_SEG, _con_sesion(trabajo), detener)


def _verificacion_entregas(detener: asyncio.Event) -> Awaitable[None]:
    def trabajo(sesion) -> None:
        from geartrace.aba.Vista.InBoundTemporizadorEntrega import InBoundTemporizadorEntrega

        InBoundTemporizadorEntrega().recibirEventoVerificacionPlazo(configuracion.ahora(), sesion)
    return _repetir("verificacion_entregas", INTERVALO_DIARIO_SEG, _con_sesion(trabajo), detener)


# (nombre, fábrica de la tarea, activa). Stock y entregas corren al arrancar la API y luego una vez al día.
TAREAS = [
    ("apagado_led", _apagado_led, True),
    ("verificacion_stock", _verificacion_stock, True),
    ("verificacion_entregas", _verificacion_entregas, True),
]


class Planificador:
    """Arranca y detiene las tareas activas (lo usa el lifespan de main.py)."""

    def __init__(self) -> None:
        self.detener = asyncio.Event()
        self.tareas: list[asyncio.Task] = []

    def iniciar(self) -> None:
        for nombre, fabrica, activa in TAREAS:
            if activa:
                self.tareas.append(asyncio.create_task(fabrica(self.detener), name=nombre))
        log.info("Planificador de Agentes Tiempo: %s", [t.get_name() for t in self.tareas])

    async def parar(self) -> None:
        self.detener.set()
        await asyncio.gather(*self.tareas, return_exceptions=True)

"""Planificador de Agentes Tiempo (componente del diagrama, ofrece ITemporizador). Infraestructura.

Tareas asyncio que arranca el `lifespan` de la API (main.py), sin librerías nuevas:
- apagado_led (activa): cada INTERVALO_LED_SEG revisa los IndicadorLED encendidos y, cuando vence su
  tiempoLimite (segundos, decisión 16), dispara InBoundTemporizadorLed.recibirEventoTiempoCumplido(indice).
  IndicadorLED no guarda la hora de encendido (no se inventan atributos): el plazo cuenta desde que el
  Planificador ve el LED encendido. Si el apagado falla (servicio LED caído), reintenta en REINTENTO_SEG.
- verificacion_stock y verificacion_entregas (preparadas, desactivadas hasta la fase 8): una vez al día
  disparan InBoundTemporizadorStock.recibirEventoVerificacionStock(fecha) e
  InBoundTemporizadorEntrega.recibirEventoVerificacionPlazo(fecha).
El trabajo con la base corre en un hilo (asyncio.to_thread) para no bloquear la API.
"""
from __future__ import annotations

import asyncio
import logging
import time
from dataclasses import dataclass, field
from typing import Awaitable, Callable

from sqlalchemy import select

from geartrace.nucleo_comun import configuracion

log = logging.getLogger("geartrace.planificador")

INTERVALO_LED_SEG = 2.0
REINTENTO_SEG = 10.0
INTERVALO_DIARIO_SEG = 24 * 60 * 60


@dataclass
class Plazo:
    """Cuándo se vio encendido un LED y cuándo vence su apagado."""

    inicio: float
    vence: float


@dataclass
class EstadoLeds:
    plazos: dict[int, Plazo] = field(default_factory=dict)


def revisar_leds(sesion, ahora: float, estado: EstadoLeds) -> list[int]:
    """Un ciclo de apagado automático. Devuelve los índices a los que se les disparó el evento."""
    from geartrace.inv.Modelo.IndicadorLED import IndicadorLED
    from geartrace.inv.Vista.InBoundTemporizadorLed import InBoundTemporizadorLed

    encendidos = {i.indiceLed: i for i in sesion.scalars(select(IndicadorLED).where(IndicadorLED.encendido.is_(True)))}
    for indice in list(estado.plazos):
        if indice not in encendidos:  # lo apagó el usuario (confirmarRetiro) u otro proceso
            del estado.plazos[indice]
    disparados = []
    for indice, indicador in encendidos.items():
        plazo = estado.plazos.setdefault(indice, Plazo(inicio=ahora, vence=ahora + (indicador.tiempoLimite or 0)))
        if ahora < plazo.vence:
            continue
        temporizador = InBoundTemporizadorLed()
        temporizador.tiempoTranscurrido = round(ahora - plazo.inicio)
        apagado = temporizador.recibirEventoTiempoCumplido(indice, sesion)
        disparados.append(indice)
        if apagado:
            del estado.plazos[indice]
        else:
            plazo.vence = ahora + REINTENTO_SEG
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
                    _con_sesion(lambda sesion: revisar_leds(sesion, time.monotonic(), estado)), detener)


def _verificacion_stock(detener: asyncio.Event) -> Awaitable[None]:
    def ciclo() -> None:
        from geartrace.inv.Vista.InBoundTemporizadorStock import InBoundTemporizadorStock

        InBoundTemporizadorStock().recibirEventoVerificacionStock(configuracion.ahora())
    return _repetir("verificacion_stock", INTERVALO_DIARIO_SEG, ciclo, detener)


def _verificacion_entregas(detener: asyncio.Event) -> Awaitable[None]:
    def ciclo() -> None:
        from geartrace.aba.Vista.InBoundTemporizadorEntrega import InBoundTemporizadorEntrega

        InBoundTemporizadorEntrega().recibirEventoVerificacionPlazo(configuracion.ahora())
    return _repetir("verificacion_entregas", INTERVALO_DIARIO_SEG, ciclo, detener)


# (nombre, fábrica de la tarea, activa). Stock y entregas se activan en la fase 8, cuando existan
# ControladorEmitirAlertaStockBajo.procesarVerificacionStock y ControladorNotificarRetrasoEntrega.verificarPlazos.
TAREAS = [
    ("apagado_led", _apagado_led, True),
    ("verificacion_stock", _verificacion_stock, False),
    ("verificacion_entregas", _verificacion_entregas, False),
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

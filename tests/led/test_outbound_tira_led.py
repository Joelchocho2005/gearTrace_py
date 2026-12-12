"""OutBoundTiraLed real (httpx) contra servidores HTTP de verdad: servicio LED simulado, lento y apagado."""
import asyncio
import time

import pytest
from fastapi import FastAPI

from geartrace.inv.Vista.OutBoundTiraLed import OutBoundTiraLed
from tests.led.conftest import CLAVE, filas


@pytest.fixture
def led_real(servidor_http, bd_led, monkeypatch):
    """geartrace_led.py simulado en un puerto real; la API apunta a él con la clave correcta."""
    import geartrace_led

    url = servidor_http(geartrace_led.app)
    monkeypatch.setenv("LED_URL", url)
    monkeypatch.setenv("LED_TIEMPO_ESPERA_SEG", "2")
    return url


def test_encender_confirma_y_actualiza_atributos(led_real, bd_led):
    tira = OutBoundTiraLed()
    respuesta = tira.enviarEncendidoLed(3, "#00ff00")
    assert respuesta.confirmado is True and respuesta.indice == 3
    assert (tira.indiceLed, tira.colorHex, tira.estadoEncendido) == (3, "#00FF00", True)
    assert filas(bd_led, "SELECT encendido FROM estado_led WHERE indice = 3") == [{"encendido": 1}]


def test_apagar_confirma_y_actualiza_atributos(led_real, bd_led):
    tira = OutBoundTiraLed()
    tira.enviarEncendidoLed(1, "#FF0000")
    respuesta = tira.enviarApagadoLed(1)
    assert respuesta.confirmado is True and tira.estadoEncendido is False
    assert filas(bd_led, "SELECT encendido FROM estado_led WHERE indice = 1") == [{"encendido": 0}]


def test_clave_incorrecta_no_confirma(led_real, monkeypatch):
    import geartrace_led

    # API y servicio comparten proceso (y entorno) en la prueba: el servicio exige otra clave
    monkeypatch.setattr(geartrace_led, "_clave_valida", lambda recibida: recibida == "solo-la-del-servicio")
    tira = OutBoundTiraLed()
    respuesta = tira.enviarEncendidoLed(0, "#00FF00")
    assert respuesta.confirmado is False and "Clave" in respuesta.mensaje
    assert tira.estadoEncendido is None


def test_indice_invalido_no_llama_al_servicio(monkeypatch, puerto_cerrado):
    monkeypatch.setenv("LED_URL", f"http://127.0.0.1:{puerto_cerrado}")
    respuesta = OutBoundTiraLed().enviarEncendidoLed(7, "#00FF00")
    assert respuesta.confirmado is False and "inválida" in respuesta.mensaje


def test_servicio_apagado_devuelve_aviso_sin_lanzar(monkeypatch, puerto_cerrado):
    monkeypatch.setenv("LED_URL", f"http://127.0.0.1:{puerto_cerrado}")
    monkeypatch.setenv("LED_TIEMPO_ESPERA_SEG", "2")
    inicio = time.perf_counter()
    respuesta = OutBoundTiraLed().enviarEncendidoLed(0, "#00FF00")
    assert time.perf_counter() - inicio <= 2.0
    assert respuesta.confirmado is False and "no disponible" in respuesta.mensaje


def test_servidor_lento_corta_en_2_s(servidor_http, monkeypatch):
    """Un servicio que tarda 3 s: OutBoundTiraLed corta a los 2 s y devuelve el aviso (EX 4.1)."""
    lento = FastAPI()

    @lento.post("/led")
    async def led():
        await asyncio.sleep(3)
        return {"confirmado": True, "indice": 0, "mensaje": "tarde"}

    monkeypatch.setenv("LED_URL", servidor_http(lento))
    monkeypatch.setenv("LED_TIEMPO_ESPERA_SEG", "2")
    monkeypatch.setenv("LED_CLAVE", CLAVE)
    inicio = time.perf_counter()
    respuesta = OutBoundTiraLed().enviarEncendidoLed(0, "#00FF00")
    transcurrido = time.perf_counter() - inicio
    assert 1.5 <= transcurrido <= 2.0  # la búsqueda completa debe caber en 2 s
    assert respuesta.confirmado is False and "no respondió en 2 s" in respuesta.mensaje


def test_servicio_colgado_corta_antes_de_2_s(monkeypatch):
    """Un puerto que acepta la conexión y nunca responde (Raspberry colgada o túnel sin destino)."""
    import socket

    with socket.socket() as escucha:
        escucha.bind(("127.0.0.1", 0))
        escucha.listen(8)  # nadie llama a accept(): la conexión queda en cola sin respuesta
        monkeypatch.setenv("LED_URL", f"http://127.0.0.1:{escucha.getsockname()[1]}")
        monkeypatch.setenv("LED_TIEMPO_ESPERA_SEG", "2")
        inicio = time.perf_counter()
        respuesta = OutBoundTiraLed().enviarEncendidoLed(0, "#00FF00")
        assert time.perf_counter() - inicio <= 2.0
    assert respuesta.confirmado is False and "no respondió en 2 s" in respuesta.mensaje

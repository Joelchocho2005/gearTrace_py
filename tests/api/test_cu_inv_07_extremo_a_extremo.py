"""Extremo a extremo en local: API (TestClient) → OutBoundTiraLed (httpx) → geartrace_led.py simulado.

Incluye la medición de RNF-PER-01 con 50 búsquedas (se informa el percentil 95).
"""
import statistics
import time

import pytest

from geartrace.inv.Modelo.IndicadorLED import IndicadorLED
from geartrace.inv.Vista.OutBoundTiraLed import OutBoundTiraLed
from tests.led.conftest import filas

RUTA = "/inv/articulos/localizar"


@pytest.fixture
def api_con_led_real(cliente, servidor_http, bd_led, monkeypatch):
    import geartrace_led
    from geartrace.inv.rutas import crear_tira_led
    from main import app

    monkeypatch.setenv("LED_URL", servidor_http(geartrace_led.app))
    monkeypatch.setenv("LED_TIEMPO_ESPERA_SEG", "2")
    app.dependency_overrides[crear_tira_led] = OutBoundTiraLed
    return cliente


def test_localizar_enciende_el_led_y_queda_en_led_local_db(api_con_led_real, como, bd_led, sesion_bd):
    r = api_con_led_real.post(RUTA, json={"txtTerminoBusqueda": "BUJ-001"}, headers=como("Mecánico"))
    assert r.json()["ledEncendido"] is True and r.json()["avisos"] == []
    assert filas(bd_led, "SELECT indice, accion, confirmado FROM comando_led") == [
        {"indice": 2, "accion": "encender", "confirmado": 1}]
    assert sesion_bd.get(IndicadorLED, 2).encendido is True  # el Planificador lo apagará


def test_rnf_per_01_50_busquedas_percentil_95(api_con_led_real, como, capsys):
    cabeceras = como("Bodeguero")
    terminos = ["FLT-001", "filtro", "BUJ-001", "amortiguador", "LUB-002"]
    tiempos = []
    for i in range(50):
        inicio = time.perf_counter()
        r = api_con_led_real.post(RUTA, json={"txtTerminoBusqueda": terminos[i % 5]}, headers=cabeceras)
        tiempos.append(time.perf_counter() - inicio)
        assert r.json()["ledEncendido"] is True
    p95 = statistics.quantiles(tiempos, n=20)[-1]
    with capsys.disabled():
        print(f"\nRNF-PER-01: 50 búsquedas con LED, mediana {statistics.median(tiempos) * 1000:.0f} ms, "
              f"p95 {p95 * 1000:.0f} ms, máximo {max(tiempos) * 1000:.0f} ms")
    assert p95 <= 2.0

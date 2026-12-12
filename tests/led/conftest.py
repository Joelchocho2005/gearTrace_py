"""Fixtures del servicio LED (geartrace_led.py) en modo simulado, con led_local.db temporal."""
from __future__ import annotations

import sqlite3

import pytest
from fastapi.testclient import TestClient

from tests.conftest import CLAVE_LED as CLAVE  # noqa: F401  (bd_led está en tests/conftest.py)


@pytest.fixture
def servicio_led(bd_led):
    import geartrace_led

    assert geartrace_led.LED_SIMULADO, "las pruebas usan la tira simulada"
    with TestClient(geartrace_led.app) as c:
        yield c


def filas(ruta, sql):
    c = sqlite3.connect(ruta)
    try:
        c.row_factory = sqlite3.Row
        return [dict(f) for f in c.execute(sql)]
    finally:
        c.close()

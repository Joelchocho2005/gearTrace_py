"""Fixtures de las pruebas de API: la app con la base SQLite en memoria (con datos de
demostración), un doble de la tira LED y sesiones iniciadas por rol."""
from __future__ import annotations

import time

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from geartrace.inv.Vista.RespuestaLed import RespuestaLed
from geartrace.nucleo_comun.base_datos import obtenerSesion

CREDENCIALES = {  # rol → (usuario, contraseña) de datos_demo.ROLES
    "Gerente": ("gerente", "Gerente#2026"),
    "Mecánico": ("mecanico", "Mecanico#2026"),
    "Bodeguero": ("bodeguero", "Bodeguero#2026"),
    "Contador": ("contador", "Contador#2026"),
    "Cliente": ("cliente", "Cliente#2026"),
    "Proveedor": ("proveedor", "Proveedor#2026"),
}


class DobleTiraLed:
    """Doble de OutBoundTiraLed. modo: ok | error | lento | caido.

    error = lanza (respaldo del controlador); caido = RespuestaLed(confirmado=False) como la real.
    """

    def __init__(self) -> None:
        self.modo = "ok"
        self.llamadas: list[tuple[int, str]] = []
        self.apagados: list[int] = []

    def enviarEncendidoLed(self, indice, color):
        self.llamadas.append((indice, color))
        if self.modo == "error":
            raise ConnectionError("Raspberry Pi sin respuesta")
        if self.modo == "lento":
            time.sleep(1.0)  # más que LED_TIEMPO_ESPERA_SEG de las pruebas (0.3 s)
        if self.modo == "caido":
            return RespuestaLed(confirmado=False, indice=indice, mensaje="Servicio LED no disponible")
        return RespuestaLed(confirmado=True, indice=indice, mensaje=f"LED {indice} encendido")

    def enviarApagadoLed(self, indice):
        self.apagados.append(indice)
        confirmado = self.modo not in ("error", "caido")
        return RespuestaLed(confirmado=confirmado, indice=indice, mensaje="apagado" if confirmado else "sin respuesta")


@pytest.fixture
def tira():
    return DobleTiraLed()


@pytest.fixture
def cliente(motor, monkeypatch, tira):
    import datos_demo
    from geartrace.inv.rutas import crear_tira_led
    from main import app

    monkeypatch.setenv("JWT_SECRETO", "secreto-solo-para-pruebas-0123456789abcdef")
    monkeypatch.setenv("LED_TIEMPO_ESPERA_SEG", "0.3")
    monkeypatch.setenv("TARIFA_HORA_MANO_OBRA", "15.00")
    monkeypatch.setenv("PLANIFICADOR_ACTIVO", "0")  # el lifespan no debe tocar la base ni el LED reales
    with Session(motor) as s:
        datos_demo.cargar(s)

    def sesion_de_prueba():
        with Session(motor, expire_on_commit=False) as s:
            yield s

    app.dependency_overrides[obtenerSesion] = sesion_de_prueba
    app.dependency_overrides[crear_tira_led] = lambda: tira
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


@pytest.fixture
def sesion_bd(motor):
    """Sesión directa a la misma base, para revisar lo que dejó la API."""
    with Session(motor) as s:
        yield s


def iniciar(cliente, rol: str) -> dict:
    usuario, contrasena = CREDENCIALES[rol]
    r = cliente.post("/seg/sesion", json={"nombreUsuario": usuario, "contrasena": contrasena})
    assert r.status_code == 200 and r.json()["token"], r.text
    return {"Authorization": f"Bearer {r.json()['token']}"}


@pytest.fixture
def como(cliente):
    """como("Gerente") → cabeceras con el token de ese rol."""
    return lambda rol: iniciar(cliente, rol)

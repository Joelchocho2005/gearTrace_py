"""Prueba de humo: los tres servicios responden GET /salud."""
from fastapi.testclient import TestClient


def test_api_salud():
    from main import app
    r = TestClient(app).get("/salud")
    assert r.status_code == 200 and r.json() == {"estado": "ok"}


def test_web_inicio_y_salud():
    from app import app
    cliente = TestClient(app)
    assert cliente.get("/salud").json() == {"estado": "ok"}
    r = cliente.get("/")
    assert r.status_code == 200 and "gt-barra-lateral" in r.text


def test_led_salud():
    from geartrace_led import app
    r = TestClient(app).get("/salud")
    assert r.status_code == 200 and r.json()["estado"] == "ok"

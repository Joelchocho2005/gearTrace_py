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
    r = cliente.get("/")  # sin sesión: al inicio de sesión (fase 4)
    assert r.status_code == 200 and str(r.url).endswith("/seg/iniciar-sesion") and 'id="txtNombreUsuario"' in r.text


def test_led_salud():
    from geartrace_led import app
    r = TestClient(app).get("/salud")
    assert r.status_code == 200 and r.json()["estado"] == "ok"

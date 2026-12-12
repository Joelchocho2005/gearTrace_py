"""Cambios de la API pedidos por la GUI (fase 4)."""
import pytest

from geartrace.inv import estado_led


def test_seleccionar_proveedor_lista_proveedores_activos(cliente, como):
    r = cliente.get("/aba/proveedores", headers=como("Bodeguero"))
    cuerpo = r.json()
    assert r.status_code == 200 and cuerpo["vista"] == "mostrarCatalogoProveedor"
    assert [p["razonSocial"] for p in cuerpo["proveedores"]] == sorted(p["razonSocial"] for p in cuerpo["proveedores"])
    assert len(cuerpo["proveedores"]) == 3 and "tablaCatalogoArticulos" not in cuerpo


def test_seleccionar_proveedor_con_ruc_trae_su_catalogo(cliente, como):
    r = cliente.get("/aba/proveedores", params={"cmbProveedor": "0190067890001"}, headers=como("Gerente"))
    codigos = {a["codigo"] for a in r.json()["tablaCatalogoArticulos"]}
    assert codigos == {"FRN-001", "FRN-002", "SUS-001", "SUS-002"}


@pytest.mark.parametrize("rol", ["Mecánico", "Contador", "Cliente"])
def test_seleccionar_proveedor_exige_permiso(cliente, como, rol):
    assert cliente.get("/aba/proveedores", headers=como(rol)).status_code == 403


def test_localizar_entrega_la_posicion_del_led(cliente, como):
    cuerpo = cliente.post("/inv/articulos/localizar", json={"txtTerminoBusqueda": "filtro de aceite"},
                          headers=como("Mecánico")).json()
    assert cuerpo["indiceLed"] == 0 and cuerpo["colorHex"] == "#00FF00" and cuerpo["ledEncendido"] is True


def test_estado_led_exige_sesion(cliente):
    assert cliente.get("/inv/led/estado").status_code == 401


def test_estado_led_sin_servicio_responde_desconectado(cliente, como, monkeypatch, puerto_cerrado):
    monkeypatch.setenv("LED_URL", f"http://127.0.0.1:{puerto_cerrado}")
    r = cliente.get("/inv/led/estado", headers=como("Bodeguero"))
    assert r.status_code == 200 and r.json() == {"conectado": False, "simulado": None}


def test_estado_led_con_servicio_simulado(servidor_http, bd_led, monkeypatch):
    import geartrace_led

    monkeypatch.setenv("LED_URL", servidor_http(geartrace_led.app))
    assert estado_led.consultar_estado_led()["conectado"] is True

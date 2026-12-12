"""Controlador de Tira LED (geartrace_led.py) en modo simulado: clave, validación y led_local.db."""
from tests.led.conftest import CLAVE, filas

CABECERA = {"X-Clave-Led": CLAVE}


def test_salud_abierta_sin_clave(servicio_led):
    r = servicio_led.get("/salud")
    assert r.status_code == 200 and r.json() == {"estado": "ok", "simulado": True}


def test_crea_las_tres_tablas(servicio_led, bd_led):
    tablas = {f["name"] for f in filas(bd_led, "SELECT name FROM sqlite_master WHERE type='table'")}
    assert {"estado_led", "comando_led", "configuracion"} <= tablas
    assert len(filas(bd_led, "SELECT * FROM estado_led")) == 5
    config = {f["clave"]: f["valor"] for f in filas(bd_led, "SELECT * FROM configuracion")}
    assert config["numero_leds"] == "5" and config["gpio"] == "18" and config["simulado"] == "1"


def test_sin_clave_o_con_clave_incorrecta_401(servicio_led, bd_led):
    cuerpo = {"indice": 0, "colorHex": "#00FF00", "accion": "encender"}
    assert servicio_led.post("/led", json=cuerpo).status_code == 401
    r = servicio_led.post("/led", json=cuerpo, headers={"X-Clave-Led": "otra"})
    assert r.status_code == 401 and r.json()["confirmado"] is False
    assert filas(bd_led, "SELECT * FROM comando_led") == []  # no se tocó la tira


def test_sin_clave_configurada_rechaza_todo(servicio_led, monkeypatch):
    monkeypatch.setenv("LED_CLAVE", "")
    r = servicio_led.post("/led", json={"indice": 0, "colorHex": "#00FF00", "accion": "encender"},
                          headers={"X-Clave-Led": ""})
    assert r.status_code == 401


def test_indice_fuera_de_rango_400(servicio_led, bd_led):
    for indice in (-1, 5, 99):
        r = servicio_led.post("/led", json={"indice": indice, "colorHex": "#00FF00", "accion": "encender"},
                              headers=CABECERA)
        assert r.status_code == 400 and r.json()["confirmado"] is False, indice
    assert filas(bd_led, "SELECT * FROM comando_led") == []


def test_color_o_accion_invalidos_400(servicio_led):
    for cuerpo in ({"indice": 1, "colorHex": "verde", "accion": "encender"},
                   {"indice": 1, "colorHex": "#00FF00", "accion": "parpadear"}):
        assert servicio_led.post("/led", json=cuerpo, headers=CABECERA).status_code == 400


def test_encender_y_apagar_quedan_en_estado_y_bitacora(servicio_led, bd_led):
    r = servicio_led.post("/led", json={"indice": 2, "colorHex": "#00ff00", "accion": "encender"}, headers=CABECERA)
    assert r.status_code == 200
    assert r.json() == {"confirmado": True, "indice": 2, "mensaje": "LED 2 encendido (simulado)"}
    estado = filas(bd_led, "SELECT * FROM estado_led WHERE indice = 2")[0]
    assert estado["encendido"] == 1 and estado["colorHex"] == "#00FF00"

    r = servicio_led.post("/led", json={"indice": 2, "colorHex": "#000000", "accion": "apagar"}, headers=CABECERA)
    assert r.json()["confirmado"] is True
    estado = filas(bd_led, "SELECT * FROM estado_led WHERE indice = 2")[0]
    assert estado["encendido"] == 0 and estado["colorHex"] == "#000000"
    bitacora = filas(bd_led, "SELECT indice, accion, confirmado FROM comando_led ORDER BY id")
    assert bitacora == [{"indice": 2, "accion": "encender", "confirmado": 1},
                        {"indice": 2, "accion": "apagar", "confirmado": 1}]


def test_fallo_de_la_tira_se_informa_sin_caer(servicio_led, bd_led, monkeypatch):
    import geartrace_led

    def falla(*_):
        raise RuntimeError("GPIO ocupado")

    monkeypatch.setattr(geartrace_led.tira, "pintar", falla)
    r = servicio_led.post("/led", json={"indice": 0, "colorHex": "#00FF00", "accion": "encender"}, headers=CABECERA)
    assert r.status_code == 200 and r.json()["confirmado"] is False and "GPIO ocupado" in r.json()["mensaje"]
    assert filas(bd_led, "SELECT encendido FROM estado_led WHERE indice = 0") == [{"encendido": 0}]
    assert filas(bd_led, "SELECT confirmado FROM comando_led") == [{"confirmado": 0}]

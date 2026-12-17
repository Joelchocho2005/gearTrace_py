"""Apagado del indicador LED: ControladorApagarIndicadorLed (por el usuario o por tiempo) y el Planificador."""
from datetime import timedelta

from geartrace.inv.Modelo.IndicadorLED import IndicadorLED
from geartrace.planificador_agentes_tiempo.planificador import REINTENTO_SEG, EstadoLeds, revisar_leds

RUTA = "/inv/articulos/localizar"


def _encender(cliente, como, termino="FLT-001"):
    r = cliente.post(RUTA, json={"txtTerminoBusqueda": termino}, headers=como("Mecánico"))
    assert r.json()["ledEncendido"] is True


def _encendido(sesion_bd, indice) -> bool:
    sesion_bd.expire_all()
    return sesion_bd.get(IndicadorLED, indice).encendido


def _fecha_encendido(sesion_bd, indice):
    sesion_bd.expire_all()
    return sesion_bd.get(IndicadorLED, indice).fechaEncendido


def test_localizar_marca_el_indicador_encendido(cliente, como, sesion_bd):
    _encender(cliente, como)
    assert _encendido(sesion_bd, 0) is True
    assert _fecha_encendido(sesion_bd, 0) is not None


def test_led_sin_confirmar_no_marca_encendido(cliente, como, tira, sesion_bd):
    tira.modo = "caido"
    r = cliente.post(RUTA, json={"txtTerminoBusqueda": "FLT-001"}, headers=como("Mecánico"))
    assert r.json()["ledEncendido"] is False
    assert _encendido(sesion_bd, 0) is False


def test_confirmar_retiro_apaga(cliente, como, tira, sesion_bd):
    _encender(cliente, como)
    r = cliente.post("/inv/indicadores/0/confirmar-retiro", headers=como("Bodeguero"))
    assert r.json() == {"vista": "mostrarIndicadorApagado", "indiceLed": 0, "codigoCaja": "CAJA-A"}
    assert tira.apagados == [0] and _encendido(sesion_bd, 0) is False
    assert _fecha_encendido(sesion_bd, 0) is None


def test_confirmar_retiro_solo_gerente_y_bodeguero(cliente, como, tira):
    _encender(cliente, como)
    r = cliente.post("/inv/indicadores/0/confirmar-retiro", headers=como("Mecánico"))
    assert r.status_code == 403 and r.json()["vista"] == "mostrarMensaje"
    assert tira.apagados == []
    assert cliente.post("/inv/indicadores/0/confirmar-retiro", headers=como("Gerente")).json()["vista"] == \
        "mostrarIndicadorApagado"


def test_confirmar_retiro_led_caido_avisa_y_sigue_encendido(cliente, como, tira, sesion_bd):
    _encender(cliente, como)
    tira.modo = "caido"
    r = cliente.post("/inv/indicadores/0/confirmar-retiro", headers=como("Bodeguero"))
    assert r.json()["vista"] == "mostrarMensaje" and "se volverá a intentar" in r.json()["texto"]
    assert _encendido(sesion_bd, 0) is True


def test_confirmar_retiro_indice_inexistente(cliente, como):
    r = cliente.post("/inv/indicadores/9/confirmar-retiro", headers=como("Bodeguero"))
    assert r.json()["vista"] == "mostrarMensaje" and "No existe" in r.json()["texto"]


def test_confirmar_retiro_requiere_sesion(cliente):
    assert cliente.post("/inv/indicadores/0/confirmar-retiro").status_code == 401


def test_planificador_apaga_al_vencer_tiempo_limite(cliente, como, tira, sesion_bd, monkeypatch):
    from geartrace.inv import ensamblado

    monkeypatch.setattr(ensamblado, "crear_tira_led", lambda: tira)
    _encender(cliente, como)  # IndicadorLED 0 con tiempoLimite = 30 s (datos de demostración)
    inicio = _fecha_encendido(sesion_bd, 0)
    estado = EstadoLeds()
    assert revisar_leds(sesion_bd, inicio + timedelta(seconds=29), estado) == []    # aún no vence
    assert revisar_leds(sesion_bd, inicio + timedelta(seconds=30), estado) == [0]   # recibirEventoTiempoCumplido(0)
    assert tira.apagados == [0] and _encendido(sesion_bd, 0) is False
    assert estado.reintentos == {} and estado.vistos == {}


def test_planificador_cuenta_desde_el_encendido_aunque_la_api_se_reinicie(cliente, como, tira, sesion_bd,
                                                                          monkeypatch):
    """Un Planificador nuevo (API reiniciada) no vuelve a empezar el plazo: usa fechaEncendido."""
    from geartrace.inv import ensamblado

    monkeypatch.setattr(ensamblado, "crear_tira_led", lambda: tira)
    _encender(cliente, como)
    inicio = _fecha_encendido(sesion_bd, 0)
    assert revisar_leds(sesion_bd, inicio + timedelta(seconds=31), EstadoLeds()) == [0]


def test_planificador_reintenta_si_el_led_no_responde(cliente, como, tira, sesion_bd, monkeypatch):
    from geartrace.inv import ensamblado

    monkeypatch.setattr(ensamblado, "crear_tira_led", lambda: tira)
    _encender(cliente, como)
    vence = _fecha_encendido(sesion_bd, 0) + timedelta(seconds=30)
    estado = EstadoLeds()
    tira.modo = "caido"
    assert revisar_leds(sesion_bd, vence, estado) == [0]
    assert _encendido(sesion_bd, 0) is True
    assert revisar_leds(sesion_bd, vence + timedelta(seconds=REINTENTO_SEG - 1), estado) == []  # espera el reintento
    tira.modo = "ok"
    assert revisar_leds(sesion_bd, vence + timedelta(seconds=REINTENTO_SEG), estado) == [0]
    assert _encendido(sesion_bd, 0) is False


def test_planificador_sin_fecha_cuenta_desde_que_lo_ve(cliente, como, tira, sesion_bd, monkeypatch):
    """LED encendido antes de la migración 0006 (sin fechaEncendido): el plazo cuenta desde que se ve."""
    from geartrace.inv import ensamblado

    monkeypatch.setattr(ensamblado, "crear_tira_led", lambda: tira)
    _encender(cliente, como)
    indicador = sesion_bd.get(IndicadorLED, 0)
    indicador.fechaEncendido = None
    sesion_bd.commit()
    visto = indicador.fechaEncendido or _ahora()
    estado = EstadoLeds()
    assert revisar_leds(sesion_bd, visto, estado) == []
    assert revisar_leds(sesion_bd, visto + timedelta(seconds=30), estado) == [0]


def test_planificador_olvida_el_led_apagado_por_el_usuario(cliente, como, tira, sesion_bd, monkeypatch):
    from geartrace.inv import ensamblado

    monkeypatch.setattr(ensamblado, "crear_tira_led", lambda: tira)
    _encender(cliente, como)
    inicio = _fecha_encendido(sesion_bd, 0)
    estado = EstadoLeds()
    tira.modo = "caido"
    revisar_leds(sesion_bd, inicio + timedelta(seconds=30), estado)  # falla: queda un reintento pendiente
    tira.modo = "ok"
    cliente.post("/inv/indicadores/0/confirmar-retiro", headers=como("Bodeguero"))
    apagados = len(tira.apagados)
    sesion_bd.expire_all()
    assert revisar_leds(sesion_bd, inicio + timedelta(seconds=100), estado) == [] and estado.reintentos == {}
    assert len(tira.apagados) == apagados  # el Planificador ya no lo intenta


def _ahora():
    from geartrace.nucleo_comun import configuracion

    return configuracion.ahora()


def test_lifespan_arranca_y_detiene_el_planificador(monkeypatch):
    from fastapi.testclient import TestClient

    from geartrace.planificador_agentes_tiempo import planificador
    from main import app

    vistas = []
    monkeypatch.setenv("PLANIFICADOR_ACTIVO", "1")
    monkeypatch.setattr(planificador, "TAREAS", [("prueba", lambda detener: _esperar(detener, vistas), True),
                                                 ("inactiva", lambda detener: _esperar(detener, ["no"]), False)])
    with TestClient(app):
        pass
    assert vistas == ["inicio", "fin"]


async def _esperar(detener, vistas):
    vistas.append("inicio")
    await detener.wait()
    vistas.append("fin")

"""POST /alexa (Intérprete de Voz, CU-EXT-01) con peticiones JSON de ejemplo de Alexa."""
import json
import uuid
from datetime import datetime, timezone

import pytest

SKILL_ID = "amzn1.ask.skill.00000000-0000-0000-0000-000000000000"


def peticion(tipo="IntentRequest", intent=None, pieza=None, skill_id=SKILL_ID) -> dict:
    solicitud = {"type": tipo, "requestId": f"amzn1.echo-api.request.{uuid.uuid4()}", "locale": "es-US",
                 "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    if intent:
        slots = {"pieza": {"name": "pieza", "value": pieza, "confirmationStatus": "NONE"}} if pieza is not None else {}
        solicitud["intent"] = {"name": intent, "confirmationStatus": "NONE", "slots": slots}
    aplicacion = {"applicationId": skill_id}
    return {
        "version": "1.0",
        "session": {"new": True, "sessionId": "amzn1.echo-api.session.prueba", "application": aplicacion,
                    "user": {"userId": "amzn1.ask.account.prueba"}},
        "context": {"System": {"application": aplicacion, "user": {"userId": "amzn1.ask.account.prueba"},
                               "device": {"deviceId": "prueba", "supportedInterfaces": {}},
                               "apiEndpoint": "https://api.amazonalexa.com"}},
        "request": solicitud,
    }


def localizar(pieza):
    return peticion(intent="LocalizarArticuloIntent", pieza=pieza)


@pytest.fixture
def alexa(cliente, tira, monkeypatch):
    """/alexa sin verificación de firma (solo en pruebas) y con el doble de la tira LED."""
    from geartrace.inv import ensamblado

    monkeypatch.setenv("ALEXA_VERIFICAR_FIRMA", "0")
    monkeypatch.setenv("ALEXA_SKILL_ID", SKILL_ID)
    monkeypatch.setattr(ensamblado, "crear_tira_led", lambda: tira)

    def enviar(cuerpo, **kw):
        return cliente.post("/alexa", content=json.dumps(cuerpo), headers={"content-type": "application/json"}, **kw)
    return enviar


def _habla(r) -> str:
    assert r.status_code == 200, r.text
    return r.json()["response"]["outputSpeech"]["ssml"]


def test_alexa_encontrado_con_ubicacion_y_led(alexa, tira):
    r = alexa(localizar("filtro de aceite"))
    texto = _habla(r)
    assert "Filtro de aceite" in texto and "estante A, caja CAJA-A" in texto and "Hay 25 unidades" in texto
    assert "Inventario crítico" not in texto and "no respondió" not in texto
    assert tira.llamadas == [(0, "#00FF00")] and r.json()["response"]["shouldEndSession"] is True


def test_alexa_no_encontrado_sin_led(alexa, tira):
    texto = _habla(alexa(localizar("turbo compresor")))
    assert "no existe o no está registrado" in texto and tira.llamadas == []


def test_alexa_stock_bajo_avisa_inventario_critico(alexa):
    texto = _habla(alexa(localizar("pastillas de freno")))
    assert "Pastillas de freno delanteras" in texto and "Inventario crítico" in texto


def test_alexa_led_caido_avisa_y_da_la_ubicacion(alexa, tira):
    tira.modo = "caido"
    texto = _habla(alexa(localizar("bujía")))
    assert "estante C, caja CAJA-C" in texto and "El indicador LED no respondió" in texto


def test_alexa_slot_vacio_pide_repetir(alexa):
    r = alexa(localizar(""))
    assert "Repítelo" in _habla(r) and r.json()["response"]["shouldEndSession"] is False


def test_alexa_intent_no_reconocido_pide_repetir(alexa):
    r = alexa(peticion(intent="AMAZON.FallbackIntent"))
    assert "Repítelo" in _habla(r) and r.json()["response"]["shouldEndSession"] is False


def test_alexa_bienvenida_pregunta_la_pieza(alexa):
    r = alexa(peticion(tipo="LaunchRequest"))
    assert "¿Qué pieza quieres localizar?" in _habla(r) and r.json()["response"]["shouldEndSession"] is False


def test_alexa_ayuda_y_salir(alexa):
    assert "dónde está el filtro de aceite" in _habla(alexa(peticion(intent="AMAZON.HelpIntent")))
    r = alexa(peticion(intent="AMAZON.StopIntent"))
    assert "Hasta luego" in _habla(r) and r.json()["response"]["shouldEndSession"] is True


def test_alexa_queda_en_auditoria(alexa, sesion_bd):
    from sqlalchemy import select

    from geartrace.seg.Modelo.RegistroAuditoria import RegistroAuditoria

    alexa(localizar("amortiguador"))
    acciones = [r.accion for r in sesion_bd.scalars(select(RegistroAuditoria))]
    assert any(a.startswith("Localizar artículo SUS-001") for a in acciones)


def test_alexa_otra_skill_rechazada(alexa, tira):
    r = alexa(peticion(intent="LocalizarArticuloIntent", pieza="filtro", skill_id="amzn1.ask.skill.otra"))
    assert r.status_code == 400 and tira.llamadas == []


def test_alexa_sin_firma_rechazada(alexa, monkeypatch, tira):
    monkeypatch.setenv("ALEXA_VERIFICAR_FIRMA", "1")
    r = alexa(localizar("filtro de aceite"))
    assert r.status_code == 400 and tira.llamadas == []


def test_alexa_firma_con_certificado_falso_rechazada(cliente, monkeypatch, tira):
    """Cabeceras de firma con un certificado que no es de Amazon: se rechaza sin descargar nada."""
    from geartrace.inv import ensamblado

    monkeypatch.setenv("ALEXA_VERIFICAR_FIRMA", "1")
    monkeypatch.setattr(ensamblado, "crear_tira_led", lambda: tira)
    r = cliente.post("/alexa", content=json.dumps(localizar("filtro de aceite")),
                     headers={"content-type": "application/json",
                              "SignatureCertChainUrl": "https://example.com/echo.api/cert.pem",
                              "Signature-256": "AAAA"})
    assert r.status_code == 400 and tira.llamadas == []

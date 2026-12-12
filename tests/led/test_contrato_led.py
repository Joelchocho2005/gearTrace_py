"""SolicitudLed y RespuestaLed: la copia del servicio LED debe coincidir con los DataTypes de INV."""
import geartrace_led

from geartrace.inv.Vista.RespuestaLed import RespuestaLed
from geartrace.inv.Vista.SolicitudLed import SolicitudLed


def _esquema(modelo):
    e = modelo.model_json_schema()
    e.pop("description", None)
    return e


def test_solicitud_led_igual_en_api_y_servicio():
    assert _esquema(SolicitudLed) == _esquema(geartrace_led.SolicitudLed)


def test_respuesta_led_igual_en_api_y_servicio():
    assert _esquema(RespuestaLed) == _esquema(geartrace_led.RespuestaLed)

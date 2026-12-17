"""Intérprete de Voz (componente del diagrama, ofrece IVoz): skill de Alexa con ask-sdk-core. Infraestructura.

Manejadores (el SDK pasa los argumentos por nombre: handler_input, exception):
- LaunchRequest: bienvenida, pregunta qué pieza busca.
- LocalizarArticuloIntent: el texto del slot `pieza` (AMAZON.SearchQuery) va a
  InBoundInterpreteVoz.recibirComandoVoz(comando) → ControladorLocalizarArticulo.procesarComandoVoz(termino);
  Alexa dice lo que arma OutBoundInterpreteVoz.enviarConfirmacionVoz(mensaje) (con ALT 3.2 y EX 4.1).
- AMAZON.FallbackIntent o slot vacío: pide repetir (CU-EXT-01 EX 2.1).
- AMAZON.HelpIntent, CancelIntent/StopIntent y SessionEndedRequest.
La verificación de firma, hora y ALEXA_SKILL_ID la hace rutas.py con ask-sdk-webservice-support.
"""
from __future__ import annotations

from ask_sdk_core.dispatch_components import AbstractExceptionHandler, AbstractRequestHandler
from ask_sdk_core.skill_builder import SkillBuilder
from ask_sdk_core.utils import get_slot, is_intent_name, is_request_type

from geartrace.nucleo_comun import configuracion

INTENT_LOCALIZAR = "LocalizarArticuloIntent"
SLOT_PIEZA = "pieza"
TEXTO_BIENVENIDA = "Bienvenido a GearTrace. ¿Qué pieza quieres localizar?"
TEXTO_AYUDA = "Puedes decir, por ejemplo: dónde está el filtro de aceite. ¿Qué pieza buscas?"
TEXTO_REPETIR = "No entendí el nombre de la pieza. Repítelo, por favor."
TEXTO_ADIOS = "Hasta luego."
TEXTO_ERROR = "Hubo un problema al consultar el inventario. Inténtalo de nuevo en un momento."
TEXTO_OTRA = "¿Buscas otra pieza?"


def _localizar(termino: str, sesion) -> str:
    """Entrega el comando a la frontera InBoundInterpreteVoz y devuelve el texto que dirá Alexa."""
    from geartrace.inv.Vista.InBoundInterpreteVoz import InBoundInterpreteVoz

    confirmacion = InBoundInterpreteVoz().recibirComandoVoz(termino, sesion)
    return confirmacion["mensajeConfirmacion"]


class Bienvenida(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return is_request_type("LaunchRequest")(handler_input)

    def handle(self, handler_input):
        return handler_input.response_builder.speak(TEXTO_BIENVENIDA).ask(TEXTO_BIENVENIDA).response


class LocalizarArticulo(AbstractRequestHandler):
    def __init__(self, sesion) -> None:
        self.sesion = sesion

    def can_handle(self, handler_input):
        return is_intent_name(INTENT_LOCALIZAR)(handler_input)

    def handle(self, handler_input):
        slot = get_slot(handler_input, SLOT_PIEZA)
        termino = (slot.value if slot is not None else None) or ""
        if not termino.strip():  # CU-EXT-01 EX 2.1
            return handler_input.response_builder.speak(TEXTO_REPETIR).ask(TEXTO_REPETIR).response
        mensaje = _localizar(termino, self.sesion)
        return handler_input.response_builder.speak(mensaje).set_should_end_session(True).response


class NoReconocido(AbstractRequestHandler):
    """AMAZON.FallbackIntent: lo dicho no coincide con ninguna frase (CU-EXT-01 EX 2.1)."""

    def can_handle(self, handler_input):
        return is_intent_name("AMAZON.FallbackIntent")(handler_input)

    def handle(self, handler_input):
        return handler_input.response_builder.speak(TEXTO_REPETIR).ask(TEXTO_REPETIR).response


class Ayuda(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return is_intent_name("AMAZON.HelpIntent")(handler_input)

    def handle(self, handler_input):
        return handler_input.response_builder.speak(TEXTO_AYUDA).ask(TEXTO_AYUDA).response


class Salir(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return (is_intent_name("AMAZON.CancelIntent")(handler_input) or is_intent_name("AMAZON.StopIntent")(handler_input)
                or is_intent_name("AMAZON.NavigateHomeIntent")(handler_input))

    def handle(self, handler_input):
        return handler_input.response_builder.speak(TEXTO_ADIOS).set_should_end_session(True).response


class FinSesion(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return is_request_type("SessionEndedRequest")(handler_input)

    def handle(self, handler_input):
        return handler_input.response_builder.response


class ErrorGeneral(AbstractExceptionHandler):
    """Cualquier fallo (p. ej. base caída): Alexa responde con un mensaje en vez de un error mudo."""

    def can_handle(self, handler_input, exception):
        return True

    def handle(self, handler_input, exception):
        import logging

        logging.getLogger("geartrace.alexa").exception("Error en la skill", exc_info=exception)
        return handler_input.response_builder.speak(TEXTO_ERROR).set_should_end_session(True).response


def crear_skill(sesion):
    """Skill para una petición: `sesion` es la sesión de BD de la ruta (dependencia obtenerSesion)."""
    constructor = SkillBuilder()
    for manejador in (Bienvenida(), LocalizarArticulo(sesion), NoReconocido(), Ayuda(), Salir(), FinSesion()):
        constructor.add_request_handler(manejador)
    constructor.add_exception_handler(ErrorGeneral())
    skill_id = configuracion.leer("ALEXA_SKILL_ID")
    if skill_id:  # el SDK rechaza peticiones de otra skill
        constructor.skill_id = skill_id
    return constructor.create()

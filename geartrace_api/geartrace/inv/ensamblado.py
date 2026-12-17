"""Ensamblado de los controladores de INV con sus colaboradores (infraestructura, no es del diagrama).

Lo usan las rutas REST y las fronteras InBound (voz y temporizador), que en el diagrama no tienen un
atributo hacia su controlador. Las pruebas reemplazan `crear_tira_led` por un doble.
"""
from __future__ import annotations

from geartrace.inv.Controlador.ControladorActivarIndicadorLed import ControladorActivarIndicadorLed
from geartrace.inv.Controlador.ControladorApagarIndicadorLed import ControladorApagarIndicadorLed
from geartrace.inv.Controlador.ControladorBuscarArticulo import ControladorBuscarArticulo
from geartrace.inv.Controlador.ControladorLocalizarArticulo import ControladorLocalizarArticulo
from geartrace.inv.Vista.OutBoundInterpreteVoz import OutBoundInterpreteVoz
from geartrace.inv.Vista.OutBoundTiraLed import OutBoundTiraLed
from geartrace.seg.Controlador.ControladorAuditoria import ControladorAuditoria
from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol


def crear_tira_led() -> OutBoundTiraLed:
    return OutBoundTiraLed()


def crear_controlador_localizar_articulo(tiraLed=None) -> ControladorLocalizarArticulo:
    return ControladorLocalizarArticulo(
        interpreteVoz=OutBoundInterpreteVoz(),
        buscarArticulo=ControladorBuscarArticulo(),
        activarIndicadorLed=ControladorActivarIndicadorLed(tiraLed=tiraLed or crear_tira_led()),
        validarRol=ControladorValidarRol(),
        auditoria=ControladorAuditoria(),
    )


def crear_controlador_apagar_indicador(tiraLed=None) -> ControladorApagarIndicadorLed:
    return ControladorApagarIndicadorLed(tiraLed=tiraLed or crear_tira_led(), validarRol=ControladorValidarRol())

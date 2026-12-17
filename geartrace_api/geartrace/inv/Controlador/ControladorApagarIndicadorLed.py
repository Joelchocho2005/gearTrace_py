"""ControladorApagarIndicadorLed: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from geartrace.inv.Modelo.IndicadorLED import IndicadorLED
    from geartrace.inv.Vista.OutBoundTiraLed import OutBoundTiraLed
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol


class ControladorApagarIndicadorLed:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(self, tiraLed: OutBoundTiraLed | None = None,
                 validarRol: ControladorValidarRol | None = None) -> None:
        self.indicadorLED: IndicadorLED | None = None
        self.tiraLed = tiraLed
        self.validarRol = validarRol  # dependencia hacia ControladorValidarRol (cambio D1 del diagrama, PENDIENTES.md)

    def confirmarRetiro(self, datos, sesion):
        """VistaApagarIndicadorLed.onConfirmarRetiroClick(): el usuario ya retiró el artículo.
        Solo Gerente y Bodeguero (permiso apagar_indicador_led)."""
        from geartrace.seg import permisos

        self.validarRol.validarRol(datos.usuario, permisos.APAGAR_INDICADOR_LED)
        apagado = self.apagarIndicador(datos.indiceLed, sesion)
        if self.indicadorLED is None:
            return {"vista": "mostrarMensaje", "texto": TEXTO_NO_EXISTE.format(indice=datos.indiceLed)}
        if not apagado:
            return {"vista": "mostrarMensaje", "texto": TEXTO_NO_APAGADO}
        return {"vista": "mostrarIndicadorApagado", "indiceLed": self.indicadorLED.indiceLed,
                "codigoCaja": self.indicadorLED.codigoCaja}

    def procesarTiempoCumplido(self, indiceLed, sesion):
        """Agente Tiempo: venció IndicadorLED.tiempoLimite (InBoundTemporizadorLed)."""
        return self.apagarIndicador(indiceLed, sesion)

    def apagarIndicador(self, indiceLed, sesion):
        """Apaga la posición en la tira y, si la Raspberry lo confirma, marca el indicador apagado.

        Devuelve True si quedó apagado. Si el servicio LED no responde, el indicador sigue «encendido»
        y el Planificador reintenta más tarde.
        """
        from geartrace.inv.Modelo.IndicadorLED import IndicadorLED

        self.indicadorLED = sesion.get(IndicadorLED, indiceLed)
        if self.indicadorLED is None:
            return False
        respuesta = self.tiraLed.enviarApagadoLed(indiceLed)
        if not getattr(respuesta, "confirmado", False):
            return False
        self.indicadorLED.encendido = False
        self.indicadorLED.fechaEncendido = None
        sesion.commit()
        return True


TEXTO_NO_EXISTE = "No existe el indicador LED {indice}."
TEXTO_NO_APAGADO = "El indicador LED no respondió; se volverá a intentar apagarlo automáticamente."

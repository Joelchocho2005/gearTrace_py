"""ControladorLocalizarArticulo: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from typing import TYPE_CHECKING

from geartrace.inv.Modelo.Articulo import Articulo
from geartrace.inv.Modelo.Caja import Caja
from geartrace.inv.Modelo.IndicadorLED import IndicadorLED
from geartrace.nucleo_comun import configuracion
from geartrace.seg import permisos

if TYPE_CHECKING:
    from geartrace.inv.Controlador.ControladorActivarIndicadorLed import ControladorActivarIndicadorLed
    from geartrace.seg.Controlador.ControladorAuditoria import ControladorAuditoria
    from geartrace.inv.Controlador.ControladorBuscarArticulo import ControladorBuscarArticulo
    from geartrace.seg.Controlador.ControladorValidarRol import ControladorValidarRol
    from geartrace.inv.Vista.OutBoundInterpreteVoz import OutBoundInterpreteVoz


class ControladorLocalizarArticulo:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Controlador
    Estereotipo: sin estereotipo
    """

    def __init__(
        self,
        interpreteVoz: OutBoundInterpreteVoz | None = None,
        buscarArticulo: ControladorBuscarArticulo | None = None,
        activarIndicadorLed: ControladorActivarIndicadorLed | None = None,
        validarRol: ControladorValidarRol | None = None,
        auditoria: ControladorAuditoria | None = None,
    ) -> None:
        self.articulo: Articulo | None = None
        self.caja: Caja | None = None
        self.interpreteVoz = interpreteVoz
        self.buscarArticulo = buscarArticulo
        self.activarIndicadorLed = activarIndicadorLed
        self.validarRol = validarRol
        self.auditoria = auditoria

    def localizarArticulo(self, datos, sesion):
        """CU-INV-07 escenario web (docs/secuencias.md). Pasos de la secuencia en los comentarios."""
        self.validarRol.validarRol(datos.usuario, permisos.LOCALIZAR_ARTICULO)
        termino = (datos.txtTerminoBusqueda or "").strip()
        if not termino:  # EX 2.1: consulta vacía
            return {"vista": "mostrarMensaje", "texto": TEXTO_TERMINO_VACIO}

        ubicacion = _ubicar(self, termino, datos.usuario, sesion)
        if ubicacion is None:  # EX 3.1 → 4. mostrarMensaje(texto)
            return {"vista": "mostrarMensaje", "texto": TEXTO_NO_ENCONTRADO.format(termino=termino)}

        # 10. mostrarUbicacionExacta(); opt [ALT 3.2 / EX 4.1] → 11. mostrarMensaje(texto) por cada aviso
        return {
            "vista": "mostrarUbicacionExacta",
            "articulo": {"codigo": self.articulo.codigo, "nombre": self.articulo.nombre},
            "lblUbicacionCaja": ubicacion["textoUbicacion"],
            "estante": self.caja.estante if self.caja else None,
            "codigoCaja": self.caja.codigoCaja if self.caja else None,
            "lblStockDisponible": self.articulo.stockActual,
            "stockMinimo": self.articulo.stockMinimo,
            "stockBajo": ubicacion["stockBajo"],
            "ledEncendido": ubicacion["ledEncendido"],
            "indiceLed": ubicacion["indiceLed"],
            "colorHex": ubicacion["colorHex"],
            "avisos": ubicacion["avisos"],
        }

    def procesarComandoVoz(self, termino, sesion):
        """CU-INV-07 por voz / CU-EXT-01: igual que la web, pero responde por interpreteVoz.

        Sin usuario autenticado ni validarRol: Alexa se verifica por su firma (fase 5).
        """
        termino = (termino or "").strip()
        if not termino:  # CU-EXT-01 EX 2.1: comando no reconocido, Alexa pide repetir
            return self.interpreteVoz.enviarConfirmacionVoz(TEXTO_VOZ_REPETIR)

        ubicacion = _ubicar(self, termino, None, sesion)
        if ubicacion is None:  # EX 3.1 / CU-EXT-01 EX 5.1 → 5. enviarConfirmacionVoz(mensaje), sin LED
            return self.interpreteVoz.enviarConfirmacionVoz(TEXTO_NO_ENCONTRADO.format(termino=termino))

        # 11. enviarConfirmacionVoz(mensaje) con los avisos de ALT 3.2 y EX 4.1 (CU-EXT-01 EX 5.2)
        self.interpreteVoz.ubicacionEncontrada = ubicacion["textoUbicacion"]
        self.interpreteVoz.advertenciaStock = TEXTO_STOCK_BAJO if ubicacion["stockBajo"] else None
        partes = [f"{self.articulo.nombre}: {ubicacion['textoUbicacion']}. "
                  f"Hay {self.articulo.stockActual} unidades."] + ubicacion["avisos"]
        return self.interpreteVoz.enviarConfirmacionVoz(" ".join(partes))


TEXTO_TERMINO_VACIO = "Ingrese el nombre o el código del artículo que desea localizar."
TEXTO_NO_ENCONTRADO = "El artículo «{termino}» no existe o no está registrado."
TEXTO_STOCK_BAJO = "Inventario crítico: el stock disponible está en el mínimo o por debajo."
TEXTO_LED_NO_DISPONIBLE = "El indicador LED no respondió; ubique la caja sin la luz."
TEXTO_SIN_CAJA = "El artículo no tiene una caja asignada."
TEXTO_SIN_INDICADOR = "La caja no tiene un indicador LED configurado."
TEXTO_VOZ_REPETIR = "No entendí el nombre de la pieza. Repítelo, por favor."

_hilos_led = ThreadPoolExecutor(max_workers=4, thread_name_prefix="led")


def _encender_led(controlador, indice, color) -> bool:
    """8. enviarEncendidoLed(indice, color) por activarIndicadorLed.tiraLed (DECISIONES.md, fase 3).

    EX 4.1 / RNF-DIS-01: OutBoundTiraLed ya espera como máximo LED_TIEMPO_ESPERA_SEG (2 s) y devuelve
    RespuestaLed(confirmado=False) si falla; esta espera en un hilo es un respaldo por si la tira se
    queda colgada. Sin confirmación se informa que el LED no está disponible y se sigue.
    """
    tira = controlador.activarIndicadorLed.tiraLed if controlador.activarIndicadorLed else None
    if tira is None:
        return False
    futuro = _hilos_led.submit(tira.enviarEncendidoLed, indice, color)
    try:
        respuesta = futuro.result(timeout=configuracion.led_espera_llamada_seg())
    except Exception:  # error inesperado o tiempo agotado (respaldo de la espera de OutBoundTiraLed)
        return False
    if isinstance(respuesta, bool):
        return respuesta
    return bool(getattr(respuesta, "confirmado", False))  # RespuestaLed


def _ubicar(controlador, termino, usuario, sesion):
    """Pasos 3 a 9 de la secuencia, comunes a la web y a la voz. None si EX 3.1 (no encontrado)."""
    # 3. consultarCoincidencias(criterio)
    coincidencias = Articulo.consultarCoincidencias(termino, sesion)
    if not coincidencias:  # EX 3.1: se registra como búsqueda fallida
        controlador.auditoria.registrarAccion(usuario, f"Búsqueda fallida: «{termino}»", sesion)
        return None
    controlador.articulo = coincidencias[0]
    avisos = []

    # 5. consultarPorArticulo(codigoArticulo)
    controlador.caja = Caja.consultarPorArticulo(controlador.articulo.codigo, sesion)
    # 6. esStockBajo() → ALT 3.2
    stock_bajo = controlador.articulo.esStockBajo()
    if stock_bajo:
        avisos.append(TEXTO_STOCK_BAJO)

    led_encendido = False
    indice_led = color_led = None  # Indicador de posición LED de la Vista (IndicadorLED.indiceLed)
    if controlador.caja is None:
        avisos.append(TEXTO_SIN_CAJA)
        texto_ubicacion = "sin caja asignada"
    else:
        texto_ubicacion = f"estante {controlador.caja.estante}, caja {controlador.caja.codigoCaja}"
        # 7. consultarPorCaja(codigoCaja)
        indicador = IndicadorLED.consultarPorCaja(controlador.caja.codigoCaja, sesion)
        if indicador is None:
            avisos.append(TEXTO_SIN_INDICADOR)
        else:
            indice_led, color_led = indicador.indiceLed, indicador.colorHex
            # 8-9. enviarEncendidoLed(indice, color) → POST /led; EX 4.1 si no responde en 2 s
            led_encendido = _encender_led(controlador, indicador.indiceLed, indicador.colorHex)
            if led_encendido:
                indicador.encendido = True  # el Planificador lo apaga al vencer tiempoLimite
                indicador.fechaEncendido = configuracion.ahora()
            else:
                avisos.append(TEXTO_LED_NO_DISPONIBLE)

    # ERS paso 4: registrar el evento en la auditoría de búsqueda
    controlador.auditoria.registrarAccion(
        usuario, f"Localizar artículo {controlador.articulo.codigo} ({texto_ubicacion}; "
                 f"LED {'encendido' if led_encendido else 'no disponible'})", sesion)
    return {"textoUbicacion": texto_ubicacion, "stockBajo": stock_bajo,
            "ledEncendido": led_encendido, "indiceLed": indice_led, "colorHex": color_led, "avisos": avisos}

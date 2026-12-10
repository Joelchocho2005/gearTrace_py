# Fase 5 · Dispositivos (tira LED) y Alexa

---

Fase 5 de GearTrace: dispositivos y voz. Lee `CLAUDE.md`, `docs/interfaces-y-despliegue.md`, `docs/secuencias.md` (las dos de CU-INV-07) y las decisiones 1, 16 y 17 de `PENDIENTES.md`. Muéstrame un plan corto antes de programar.

Objetivo: que localizar un artículo encienda la luz real (o simulada en el PC) en 2 s o menos, que se apague sola, y que el mismo caso funcione por voz.

Tareas
1. **Controlador de Tira LED** (`geartrace_led/geartrace_led.py`): FastAPI en `127.0.0.1:8100` (en la Raspberry lo expone el túnel de ngrok); rechaza con 401 toda petición sin la cabecera `X-Clave-Led` igual a `LED_CLAVE`; `POST /led` recibe `SolicitudLed` y responde `RespuestaLed` (400 si el índice no está entre 0 y 4); usa rpi_ws281x (5 LED, GPIO 18, brillo moderado) y, si `LED_SIMULADO=1`, solo registra. Guarda estado y bitácora en `led_local.db` (tablas `estado_led`, `comando_led`, `configuracion`). `GET /salud`.
2. **DataTypes** `SolicitudLed` y `RespuestaLed` como clases Pydantic en `geartrace_api/geartrace/inv/Vista/` (o donde lo decidas dentro de INV; dime dónde y por qué).
3. **OutBoundTiraLed** real: `enviarEncendidoLed(indice, color)` y `enviarApagadoLed(indice)` con httpx hacia `LED_URL` (en producción, el dominio de ngrok) y la cabecera `X-Clave-Led`, tiempo máximo `LED_TIEMPO_ESPERA_SEG` (2 s), actualiza sus atributos `indiceLed`, `colorHex`, `estadoEncendido`. Ante error o tiempo agotado no lanza: devuelve `RespuestaLed(confirmado=False, ...)` para que el controlador muestre el aviso EX 4.1.
4. **Apagado**: `ControladorApagarIndicadorLed.procesarTiempoCumplido(indiceLed)`, `confirmarRetiro()`, `apagarIndicador(indiceLed)`; **Planificador de Agentes Tiempo** (tareas asyncio en el `lifespan` de la API) que llama a `InBoundTemporizadorLed.recibirEventoTiempoCumplido(indice)` cuando vence `IndicadorLED.tiempoLimite`. Deja preparados (sin activar la lógica, si sus controladores aún no existen) los disparos de `InBoundTemporizadorStock` e `InBoundTemporizadorEntrega`.
5. **Intérprete de Voz**: `POST /alexa` en la API (en producción, la URL HTTPS de Railway) con `ask-sdk-core` y `ask-sdk-webservice-support` (verificación de firma y de `ALEXA_SKILL_ID`; desactivable solo en pruebas). El handler entrega el slot a `InBoundInterpreteVoz.recibirComandoVoz(comando)`, que llama a `ControladorLocalizarArticulo.procesarComandoVoz(termino)`; la respuesta hablada sale de `OutBoundInterpreteVoz.enviarConfirmacionVoz(mensaje)` e incluye los avisos de ALT 3.2 y EX 4.1. Intent no reconocido → pide repetir (CU-EXT-01 EX 2.1).
6. Archivo `geartrace_api/alexa/modelo-interaccion.json` (es-US: nombre de invocación, un intent `LocalizarArticuloIntent` con slot `AMAZON.SearchQuery`, frases de ejemplo) y pasos para crear la skill en modo desarrollo en `geartrace_api/alexa/LEEME.md` (el endpoint de la skill es `https://<app>.up.railway.app/alexa`).
7. Pruebas: servicio LED en modo simulado; `OutBoundTiraLed` con servidor lento (> 2 s) que debe devolver aviso sin romper la búsqueda; `/alexa` con peticiones JSON de ejemplo (encontrado, no encontrado, stock bajo, LED caído); medición de tiempo extremo a extremo en local de 50 búsquedas (RNF-PER-01, informa el percentil 95).

Listo cuando
- En el PC, localizar un artículo deja registro de "LED encendido" en `led_local.db` y se apaga solo al vencer el tiempo.
- Con el servicio LED apagado, la búsqueda termina con el aviso en ≤ 2 s (RNF-DIS-01).
- `/alexa` responde bien a los JSON de prueba.
- `pytest -q` pasa.

Al terminar: dime qué falta probar en la Raspberry real y commit `fase 5: tira LED, apagado automático y Alexa`.

# Interfaces con otros sistemas, componentes y despliegue

## Interfaz con la tira LED (outbound)
Clase de frontera: `OutBoundTiraLed` (módulo INV, subpaquete Vista). Atributos: `indiceLed`, `colorHex`, `estadoEncendido`. Operaciones del diagrama de clases: `enviarEncendidoLed(indice, color)`, `enviarApagadoLed(indice)`.

«DataType» (clases Pydantic, módulo INV):
| DataType | Atributo | Tipo | Restricción |
|---|---|---|---|
| SolicitudLed | indice | int | 0 a 4 (maqueta de 5 posiciones) |
| | colorHex | str | `#RRGGBB` |
| | accion | str | `encender` o `apagar` |
| RespuestaLed | confirmado | bool | True si la Raspberry ejecutó la acción |
| | indice | int | posición afectada |
| | mensaje | str | confirmación o error |

Física: `POST /led` en `http://127.0.0.1:8100` (servicio `geartrace-led`, misma Raspberry), JSON `SolicitudLed` → `RespuestaLed`. Índice fuera de rango → HTTP 400 sin encender nada. Sin respuesta en 2 s → se registra el fallo, se avisa en pantalla y el caso de uso continúa. Señal: GPIO 18 (PWM), 5 V y tierra común hacia la WS2812B.

Apagado: `InBoundTemporizadorLed.recibirEventoTiempoCumplido(indice)` → `ControladorApagarIndicadorLed.procesarTiempoCumplido(indiceLed)` cuando vence `IndicadorLED.tiempoLimite`; o el usuario con `VistaApagarIndicadorLed.onConfirmarRetiroClick()`.

## Intérprete de voz (Alexa)
- Entrada: `InBoundInterpreteVoz` (atributos `comandoVozRecibido`, `terminoPiezaExtraido`; operación `recibirComandoVoz(comando)`), en `POST /alexa` de la API, que llega por el dominio de ngrok.
- Salida: `OutBoundInterpreteVoz` (atributos `mensajeConfirmacion`, `ubicacionEncontrada`, `advertenciaStock`; operación `enviarConfirmacionVoz(mensaje)`), que arma la respuesta JSON de la skill.
- Skill personalizada en modo desarrollo (Alexa Developer Console, no publicada), idioma es-US, un intent con un slot `AMAZON.SearchQuery` para el nombre o código de la pieza. Verificar la firma de las peticiones con `ask-sdk-webservice-support`.

## Facturación electrónica (solo diseño)
`InBoundFacturacionElectronica` y `OutBoundFacturacionElectronica` (módulo FIN) se mantienen como interfaz de diseño por decisión del grupo (2026-12-06). Las facturas las emite el propio taller; no hay integración tributaria ni servicio externo. Ver `pendientes-iniciales.md` para cómo implementarlas.

## Componentes (diagrama «Componentes y Despliegue»)
| Componente | Ofrece | Requiere | Artefacto |
|---|---|---|---|
| Vistas INV/SER/ABA/FIN/CLI/SEG | IPaginasWeb | IInventario / IServicioTecnico / IAbastecimiento / IFacturacion / IClientes / ISeguridad | geartrace_web (app.py, vercel.json), templates/*.html, static/ |
| Gestión de Inventario y Almacén | IInventario | ISeguridad, ITiraLed | geartrace_api |
| Gestión de Vehículos y Servicio Técnico | IServicioTecnico | ISeguridad, IInventario, IClientes | geartrace_api |
| Gestión de Proveedores y Abastecimiento | IAbastecimiento | ISeguridad, IInventario | geartrace_api |
| Gestión de Facturación y Contabilidad | IFacturacion | ISeguridad, IServicioTecnico, IClientes | geartrace_api |
| Gestión de Clientes | IClientes | ISeguridad | geartrace_api |
| Gestión de Usuarios y Seguridad | ISeguridad | — | geartrace_api |
| Intérprete de Voz | IVoz (POST /alexa) | IInventario | geartrace_api |
| Planificador de Agentes Tiempo | ITemporizador | IInventario, IAbastecimiento | geartrace_api |
| Núcleo Común | IPersistencia | IBaseDatos | geartrace_api |
| Controlador de Tira LED | ITiraLed (POST /led) | IGpio (rpi_ws281x) | geartrace_led.py |

Agentes Tiempo (InBound que dispara el Planificador): `InBoundTemporizadorLed` (apagado automático), `InBoundTemporizadorStock.recibirEventoVerificacionStock(fecha)` → `ControladorEmitirAlertaStockBajo.procesarVerificacionStock(fecha)`, `InBoundTemporizadorEntrega.recibirEventoVerificacionPlazo(fecha)` → `ControladorNotificarRetrasoEntrega.verificarPlazos(fecha)`. Implementar con tareas `asyncio` en el `lifespan` de FastAPI (sin librerías nuevas).

## Nodos y comunicaciones
| Nodo | Qué corre | Comunicación |
|---|---|---|
| Equipo del usuario | Navegador (PC, tableta, celular) | HTTPS 443 → Vercel |
| Vercel (nube) | geartrace_web, Python 3.13 (Vercel Functions), sin datos; `API_URL` = dominio ngrok | HTTPS REST JSON → ngrok |
| ngrok Edge «third-party» | dominio fijo `<dominio>.ngrok-free.app` | túnel TLS → Raspberry :8000 |
| Raspberry Pi 4 Model B «device» | Raspberry Pi OS Lite 64 bits (Debian 13), Python 3.13; Uvicorn :8000; servicio LED 127.0.0.1:8100 como root; `geartrace.db` y `led_local.db` | HTTP JSON 127.0.0.1:8100 (2 s); GPIO 18 |
| Tira WS2812B «device» | 5 LED, uno por caja | GPIO 18 (PWM), 5 V, GND |
| Amazon Echo + Alexa Cloud (opcional) | skill en modo desarrollo | HTTPS JSON firmado → /alexa por ngrok |

## systemd y scripts (nombres del diagrama)
- `geartrace-api.service`: Uvicorn de la API, `Restart=always`.
- `geartrace-led.service`: `geartrace_led.py` como root.
- `geartrace-ngrok.service`: ejecuta `iniciar_ngrok.sh`, que espera red y que la API responda en `/salud` antes de abrir el túnel con el dominio fijo.
- `geartrace-ngrok-vigia.timer`: cada minuto ejecuta `vigilar_ngrok.sh`, que reinicia el túnel si se cayó (consulta la API local de ngrok en 127.0.0.1:4040 o el dominio público).
- `geartrace-respaldo.timer`: diario, `sqlite3 geartrace.db ".backup ..."`, conserva 7 días.
- `instalar.sh` (instala todo y habilita servicios), `iniciar_bd.sh` (Alembic + datos de demostración), `.env` y `ngrok.yml` (con plantillas `.ejemplo`).
- Regla del grupo: **ngrok nunca se inicia a mano**.
- Por confirmar: que la red del laboratorio de HCI permita la conexión saliente de ngrok.

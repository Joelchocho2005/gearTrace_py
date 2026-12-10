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

Física: la API (Railway) llama a `POST /led` en `LED_URL` = dominio fijo de ngrok, que entra por túnel al servicio `geartrace-led` (`127.0.0.1:8100` en la Raspberry), con la cabecera `X-Clave-Led`. JSON `SolicitudLed` → `RespuestaLed`. Índice fuera de rango → HTTP 400 sin encender nada. Sin respuesta en 2 s → se registra el fallo, se avisa en pantalla y el caso de uso continúa. Señal: GPIO 18 (PWM), 5 V y tierra común hacia la WS2812B.

Apagado: `InBoundTemporizadorLed.recibirEventoTiempoCumplido(indice)` → `ControladorApagarIndicadorLed.procesarTiempoCumplido(indiceLed)` cuando vence `IndicadorLED.tiempoLimite`; o el usuario con `VistaApagarIndicadorLed.onConfirmarRetiroClick()`.

## Intérprete de voz (Alexa)
- Entrada: `InBoundInterpreteVoz` (atributos `comandoVozRecibido`, `terminoPiezaExtraido`; operación `recibirComandoVoz(comando)`), en `POST /alexa` de la API en Railway (URL HTTPS pública).
- Salida: `OutBoundInterpreteVoz` (atributos `mensajeConfirmacion`, `ubicacionEncontrada`, `advertenciaStock`; operación `enviarConfirmacionVoz(mensaje)`), que arma la respuesta JSON de la skill.
- Skill personalizada en modo desarrollo (Alexa Developer Console, no publicada), idioma es-US, un intent con un slot `AMAZON.SearchQuery` para el nombre o código de la pieza. Verificar la firma de las peticiones con `ask-sdk-webservice-support`.

## Facturación electrónica (solo diseño)
`InBoundFacturacionElectronica` y `OutBoundFacturacionElectronica` (módulo FIN) se mantienen como interfaz de diseño por decisión del grupo (2026-12-06). Las facturas las emite el propio taller; no hay integración tributaria ni servicio externo. Ver `pendientes-iniciales.md` para cómo implementarlas.

## Componentes (diagrama «Componentes y Despliegue»)
| Componente | Ofrece | Requiere | Artefacto |
|---|---|---|---|
| Vistas INV/SER/ABA/CLI/SEG (taller) | IPaginasWeb | IInventario / IServicioTecnico / IAbastecimiento / IClientes / ISeguridad | geartrace_web (Vercel) |
| Vistas CLI/SEG (cliente) | IPantallasMovil | IClientes / ISeguridad | geartrace_movil (PWA) |
| Vistas FIN/SEG (contador) | IVentanasEscritorio | IFacturacion / ISeguridad | geartrace_escritorio (pywebview) |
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

## Nodos y comunicaciones (pestaña «Despliegue hecho en clases»)
| Nodo | Qué corre | Comunicación (etiqueta del diagrama) |
|---|---|---|
| Equipo del taller «device» | Navegador (PC o celular) | Internet (HTTPS) → Vercel |
| Vercel (nube) «device» | geartrace_web y los archivos de la PWA, Python 3.13, sin datos | Internet (HTTPS) → Railway |
| Celular del cliente «device» | geartrace_movil (PWA instalada) | Internet (HTTPS) → Railway |
| PC del contador «device» | geartrace_escritorio (Python 3.13, pywebview) | Internet (HTTPS) → Railway |
| Railway (nube) «device» | geartrace_api, Python 3.13 | Internet (conexión segura) → Supabase; Internet (HTTPS) → ngrok |
| Supabase (nube) «device» | PostgreSQL, esquemas seg, cli, inv, ser, aba, fin | — |
| ngrok (nube) «third-party» | dominio fijo gratuito | Túnel seguro → Raspberry |
| Raspberry Pi 4 Model B «device» | Raspberry Pi OS Lite 64 bits, Python 3.13; solo servicio LED (root) y `led_local.db` | GPIO (cable) → Tira |
| Tira WS2812B «device» | 5 LED, uno por caja | GPIO 18 (PWM), 5 V, GND |
| Amazon Echo + Alexa Cloud (opcional) | skill en modo desarrollo | Internet (HTTPS) → /alexa en Railway |

## systemd y scripts de la Raspberry (nombres del diagrama)
- `geartrace-led.service`: `geartrace_led.py` como root.
- `geartrace-ngrok.service`: ejecuta `iniciar_ngrok.sh`, que espera red y que el servicio LED responda en `/salud` antes de abrir el túnel con el dominio fijo hacia el puerto 8100.
- `geartrace-ngrok-vigia.timer`: cada minuto ejecuta `vigilar_ngrok.sh`, que reinicia el túnel si se cayó (consulta la API local de ngrok en 127.0.0.1:4040 o el dominio público).
- `instalar.sh` (instala lo del servicio LED y habilita servicios), `.env` y `ngrok.yml` (con plantillas `.ejemplo`).
- Ya no corren en la Raspberry: la API, la base principal, el respaldo ni `iniciar_bd.sh` (ahora `herramientas/iniciar_bd.sh`).
- Regla del grupo: **ngrok nunca se inicia a mano**.
- Por confirmar: que la red del laboratorio de HCI permita la conexión saliente de ngrok.

## Nube (plan gratis, sin tarjeta)
- Railway: API, $5 de uso al mes; se duerme sin tráfico, por eso un monitor llama a `/salud` cada 5 minutos.
- Supabase: PostgreSQL 500 MB, dos proyectos (`geartrace` y `geartrace-pruebas`); se pausa tras 7 días sin actividad (el monitor también lo evita); sin respaldos automáticos en el plan gratis, por eso el respaldo diario va por GitHub Actions.
- Vercel: web del taller y PWA del cliente.

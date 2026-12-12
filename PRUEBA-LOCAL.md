# Probar GearTrace en local: tu PC + Raspberry Pi + Alexa

Montaje final del grupo: **sin nube**. Todo corre en tu PC menos la tira LED (Raspberry Pi) y la voz
(Echo, a través de Alexa Cloud). No se abre ningún puerto en el router.

```
Navegador (tu PC) ─────────► web del taller :3000 ─┐
App del contador (tu PC) ──► front FIN/SEG ────────┤
                                                    ▼
Echo ─► Alexa Cloud ─HTTPS─► ngrok (tu PC) ──► API :8000 ──► PostgreSQL local :5434
                                                    │
                                                    └─ red local (Wi-Fi o cable) ─► Raspberry :8100 ─GPIO 18─► tira
```

Qué corre en cada equipo:

| Equipo | Qué corre | Cómo |
|---|---|---|
| Tu PC | PostgreSQL, API, web del taller, PWA, túnel de ngrok | `./levantar.sh` (o `python herramientas/levantar_desarrollo.py`) |
| Tu PC | App del contador (Emitir factura interna) | `python geartrace_escritorio/escritorio.py` |
| Raspberry Pi | `geartrace_led.py` (Controlador de Tira LED) | servicio de systemd, arranca solo |
| Echo | La skill «gear trace» en modo desarrollo | cuenta de Amazon Developer |

## 1. Raspberry Pi (una sola vez)

1. **Conexión de la tira WS2812B (5 LED):** DIN → **GPIO 18 (pin 12)**, GND de la tira → GND de la
   Raspberry (pin 6), y 5 V de una fuente (con 5 LED a brillo 64 basta el pin 2 de 5 V de la Raspberry).
2. Copia el repositorio a la Raspberry (con `git clone` o una memoria USB) y ejecuta:
   ```bash
   sudo raspberry/instalar.sh
   ```
   Instala `geartrace_led.py` en `/opt/geartrace_led`, crea su `.env` con una clave nueva y deja el
   servicio `geartrace-led` arrancando solo al encender. Al final muestra **la IP y la clave**.
3. Comprueba desde tu PC: `curl http://<IP de la Raspberry>:8100/salud` → `{"estado":"ok","simulado":false}`.

Registro del servicio: `journalctl -u geartrace-led -f`.

## 2. Tu PC

En el `.env` de la raíz del repositorio:

```ini
LED_URL=http://<IP de la Raspberry>:8100    # la que mostró instalar.sh
LED_CLAVE=<la misma clave que mostró instalar.sh>
NGROK_DOMINIO=<tu-dominio>.ngrok-free.app   # para Alexa (paso 3); vacío = sin voz
ALEXA_SKILL_ID=amzn1.ask.skill....          # paso 3
ALEXA_VERIFICAR_FIRMA=1
```

Luego `./levantar.sh`. El lanzador:
- no levanta el LED simulado porque `LED_URL` apunta a la Raspberry, y avisa si no responde;
- abre el túnel `https://NGROK_DOMINIO → API` si `NGROK_DOMINIO` tiene valor.

Sin Raspberry (solo el PC): deja `LED_URL=http://127.0.0.1:8100` y el lanzador usa el LED simulado.

> **Red del laboratorio:** algunas redes Wi-Fi aíslan a los equipos entre sí y tu PC no ve a la
> Raspberry. Si `curl http://<IP>:8100/salud` no responde desde el PC, usa el hotspot del celular para
> los dos equipos o une el PC y la Raspberry con un cable de red.
>
> **IP que cambia:** si el router le da otra IP a la Raspberry, actualiza `LED_URL`. Para evitarlo,
> reserva la IP en el router o usa `http://<nombre-de-la-raspberry>.local:8100`.

## 3. Alexa (una sola vez)

1. **ngrok en tu PC** (plan gratis): crea la cuenta en <https://dashboard.ngrok.com>, ejecuta
   `ngrok config add-authtoken <token>` y, en *Domains*, reclama tu **dominio fijo gratuito**
   (`algo.ngrok-free.app`). Ponlo en `NGROK_DOMINIO`.
2. **La skill:** sigue la sección 3 de [`ALEXA.md`](ALEXA.md), con este cambio en el paso *Endpoint*:
   - *Default Region*: `https://<tu-dominio>.ngrok-free.app/alexa`.
   - Certificado: *My development endpoint is a sub-domain of a domain that has a wildcard
     certificate from a certificate authority*.
3. Copia el *Skill ID* a `ALEXA_SKILL_ID` y reinicia el lanzador.
4. Prueba en el simulador de la consola o en el Echo: «Alexa, abre gear trace» → «¿Qué pieza quieres
   localizar?» → «el filtro de aceite».

Alexa solo llega mientras tu PC tiene el lanzador corriendo (el túnel vive con él).

## 4. Recorrido de prueba de los 4 casos de uso

Usuarios: `gerente / Gerente#2026`, `mecanico / Mecanico#2026`, `bodeguero / Bodeguero#2026`,
`contador / Contador#2026`. El menú de la izquierda muestra a cada rol solo sus pantallas.

| CU | Quién | Dónde | Qué probar |
|---|---|---|---|
| Localizar artículo | Mecánico | http://localhost:3000 | «filtro de aceite» (se enciende la caja A y a los 30 s se apaga sola), «pastillas» (inventario crítico), «turbo» (no encontrado), vacío; con la Raspberry desenchufada, aviso en ≤ 2 s |
| Localizar por voz | — | Echo | «Alexa, pregunta a gear trace dónde está la bujía de iridio» |
| Registrar orden de trabajo | Gerente | http://localhost:3000 | `PBA-5678` (crea la OT), `ABC-1234` con 78 000 km (pide confirmar), `GBC-9012` (OT activa), `GYE-0457` (no registrado) |
| Crear pedido de reposición | Bodeguero | http://localhost:3000 | proveedor «Frenos y Suspensiones Cuenca», 3 artículos, uno repetido, cantidad −2, emitir y «Descargar PDF» |
| Emitir factura interna | Contador | app de escritorio | `OT-2026-001` (con repuestos), `OT-2026-002` (sin repuestos), escribir `OT-2026-003` (no concluida), «Descargar PDF» |

**Volver a los datos de demostración** (cada factura u orden creada cambia los datos):
`python herramientas/levantar_desarrollo.py --reiniciar-demo` borra la base **local** y la vuelve a crear.

## 5. Si algo falla

| Síntoma | Qué revisar |
|---|---|
| «El indicador LED no respondió» siempre | `LED_URL` (IP), `LED_CLAVE` igual en los dos `.env`, `systemctl status geartrace-led` en la Raspberry, red (ver el aviso del paso 2) |
| La barra superior dice «Raspberry sin conexión» | Lo mismo: la API no alcanza `LED_URL/salud` |
| El LED se enciende pero no se apaga | `PLANIFICADOR_ACTIVO=1`; se apaga a los `tiempoLimite` segundos (30 en la demo) |
| Colores cambiados en la tira | Algunas WS2812B son GRB: anótalo y se ajusta el orden en `geartrace_led.py` |
| Alexa: «hubo un problema con la respuesta» | Lanzador corriendo, línea `[ngrok]` sin errores, endpoint con `/alexa`, `ALEXA_SKILL_ID` igual |
| `ngrok`: «authentication failed» | Falta `ngrok config add-authtoken` en tu PC |

# Alexa, tira LED y enlaces: configuración fuera del código

> **Montaje vigente (sin nube):** la API corre en el PC del taller y Alexa llega por un túnel de ngrok
> que abre el lanzador en ese PC; la Raspberry se alcanza por la red local. Los pasos están en
> [`PRUEBA-LOCAL.md`](PRUEBA-LOCAL.md). De esta guía sigue valiendo la **sección 3** (crear la skill), con el
> endpoint `https://<tu-dominio>.ngrok-free.app/alexa`. Lo demás describe el despliegue en Railway,
> que queda como alternativa.

Esta guía junta todo lo que se configura **en las cuentas y en los equipos**, no en el código: la
skill de Alexa, las variables de Railway, el túnel de ngrok de la Raspberry y cómo se conectan entre
sí. Todo es en plan gratis. La parte técnica de la skill está en `geartrace_api/alexa/LEEME.md`.

> Los scripts de systemd y de ngrok de la Raspberry (`raspberry/`) llegan en la fase 7. Aquí se
> dice qué valores necesitan; la fase 7 dejará los archivos.

## 1. El mapa de los enlaces

```
Amazon Echo ─► Alexa Cloud ──HTTPS──► https://<app>.up.railway.app/alexa          (API en Railway)
                                              │
                                              │ HTTPS + cabecera X-Clave-Led
                                              ▼
                              https://<dominio>.ngrok-free.app/led                (túnel de ngrok)
                                              │ túnel seguro
                                              ▼
                              Raspberry Pi: 127.0.0.1:8100 (geartrace_led.py) ──GPIO 18──► tira
```

Hay **tres direcciones** que se copian de un lugar a otro. Anótalas cuando las tengas:

| Dirección | De dónde sale | Dónde se pega |
|---|---|---|
| `https://<app>.up.railway.app` | Railway → servicio de la API → *Settings* → *Networking* → *Generate Domain* | Consola de Alexa (endpoint, con `/alexa` al final) y Vercel (`API_URL`) |
| `<dominio>.ngrok-free.app` | ngrok → *Domains* (el dominio fijo gratis de la cuenta) | Railway (`LED_URL`, con `https://` adelante) y Raspberry (`NGROK_DOMINIO`, sin `https://`) |
| `amzn1.ask.skill.…` (id de la skill) | Consola de Alexa → lista de skills → *Copy Skill ID* | Railway (`ALEXA_SKILL_ID`) |

Y **un secreto compartido**, `LED_CLAVE`, que debe ser **idéntico** en Railway y en la Raspberry.
Genéralo una vez, por ejemplo con `python -c "import secrets; print(secrets.token_urlsafe(24))"`.
No lo subas a Git ni lo pegues en el chat del grupo: compártelo por un canal privado.

## 2. Variables por lugar

### Railway (API, `geartrace_api`)

En el servicio de la API → *Variables*:

| Variable | Valor | Para qué |
|---|---|---|
| `LED_URL` | `https://<dominio>.ngrok-free.app` | Dónde está el servicio LED (sin `/led` al final) |
| `LED_CLAVE` | el secreto compartido | Cabecera `X-Clave-Led`; la misma que en la Raspberry |
| `LED_TIEMPO_ESPERA_SEG` | `2` | Espera máxima del LED (RNF-DIS-01) |
| `ALEXA_SKILL_ID` | `amzn1.ask.skill.…` | Rechaza peticiones de otras skills |
| `ALEXA_VERIFICAR_FIRMA` | `1` | Verifica la firma de Amazon. **Nunca 0 en Railway** |
| `PLANIFICADOR_ACTIVO` | `1` | Apaga el LED solo al vencer `tiempoLimite` |
| `DATABASE_URL`, `JWT_SECRETO`, `JWT_HORAS_SESION`, `TARIFA_HORA_MANO_OBRA`, `GEARTRACE_ENTORNO=produccion` | (fase 7) | El resto de la API |

`PORT` lo pone Railway solo; no lo definas.

### Raspberry Pi (servicio LED, `geartrace_led.py`)

En el `.env` de la Raspberry (lo lee systemd; la fase 7 deja la plantilla `raspberry/.env.ejemplo`):

| Variable | Valor | Para qué |
|---|---|---|
| `LED_CLAVE` | el secreto compartido | Rechaza con 401 a quien no la mande |
| `LED_SIMULADO` | `0` | Usa la tira real por GPIO 18 (en el PC es `1`) |
| `LED_BRILLO` | `64` (0 a 255) | Brillo moderado; súbelo solo si la fuente de 5 V aguanta |
| `LED_BD` | `led_local.db` | Base local con el estado y la bitácora de la tira |
| `NGROK_DOMINIO` | `<dominio>.ngrok-free.app` | Lo usa `iniciar_ngrok.sh` para abrir el túnel |

Y en `ngrok.yml` va el *authtoken* de la cuenta de ngrok (ngrok → *Your Authtoken*).

### Vercel (web del taller y PWA)

| Variable | Valor |
|---|---|
| `API_URL` | `https://<app>.up.railway.app` |

### Tu PC (desarrollo)

Todo va en el `.env` de la raíz del repositorio (copia de `.env.ejemplo`; el lanzador lo crea y
genera `JWT_SECRETO` y `LED_CLAVE`). En el PC: `LED_URL=http://127.0.0.1:8100` y `LED_SIMULADO=1`.
La skill de Alexa **no** puede llamar a tu PC: para probar con voz hace falta la API en Railway.

## 3. Crear la skill de Alexa (modo desarrollo, nunca publicada)

Necesitas una cuenta de Amazon Developer (gratis): <https://developer.amazon.com/alexa/console/ask>.
Usa **la misma cuenta de Amazon** con la que está registrado el Echo del taller; así la skill en
desarrollo aparece sola en ese Echo, sin publicarla.

1. **Crear la skill.** *Create Skill* y completa:
   - *Skill name*: `GearTrace`.
   - *Primary locale*: **Spanish (US)**.
   - Tipo de experiencia: *Other*. Modelo: **Custom**.
   - *Hosting services*: **Provision your own** (la skill vive en nuestra API, no en AWS Lambda).
   - Plantilla: **Start from Scratch**. Luego *Create Skill*.
2. **Modelo de interacción.** Menú izquierdo → *Interaction Model* → **JSON Editor**. Borra lo que
   haya, pega el contenido de `geartrace_api/alexa/modelo-interaccion.json` y pulsa *Save*.
   Comprueba que en *Invocations* → *Skill Invocation Name* quedó `gear trace`.
3. **Endpoint.** Menú izquierdo → *Endpoint*:
   - Tipo: **HTTPS**.
   - *Default Region*: `https://<app>.up.railway.app/alexa`.
   - Tipo de certificado: para un dominio `*.up.railway.app` elige *My development endpoint is a
     sub-domain of a domain that has a wildcard certificate from a certificate authority*. Si la
     prueba falla por SSL, cambia a *…has a certificate from a trusted certificate authority*.
   - *Save*.
4. **Id de la skill.** Vuelve a la lista de skills (*Alexa Skills*) → bajo el nombre, *Copy Skill
   ID*. Pégalo en Railway como `ALEXA_SKILL_ID` (Railway vuelve a desplegar la API solo).
5. **Construir.** *Build Skill* (arriba). Espera a que diga que terminó sin errores.
6. **Activar las pruebas.** Pestaña **Test** → cambia *Skill testing is enabled in* de *Off* a
   **Development**.
7. **Probar en el simulador** (escribe o habla, en español):
   - `abre gear trace` → «Bienvenido a GearTrace. ¿Qué pieza quieres localizar?»
   - `dónde está el filtro de aceite` → estante y caja, y la tira enciende la caja A.
   - `pregunta a gear trace dónde están las pastillas de freno` → ubicación con aviso «Inventario
     crítico» (frase de una sola vez, sin abrir antes la skill).
   - `pregunta a gear trace dónde está el turbo` → «no existe o no está registrado».
8. **Probar en el Echo.** En la app de Alexa del celular, con la misma cuenta, el idioma del Echo
   debe ser **Español (Estados Unidos)**. Di «Alexa, abre gear trace».

**No** completes *Distribution* ni *Certification*: la skill se queda en desarrollo (regla del
grupo y plan gratis). Las skills en desarrollo solo funcionan para la cuenta que las creó y los
correos que agregues en *Test* → *Beta test* (opcional, hasta 500 personas).

## 4. Comprobar que todo está enlazado

En este orden; si un paso falla, los siguientes también fallarán:

1. **Servicio LED en la Raspberry:** en la propia Raspberry, `curl http://127.0.0.1:8100/salud` →
   `{"estado":"ok","simulado":false}`.
2. **Túnel de ngrok:** desde cualquier equipo, `curl https://<dominio>.ngrok-free.app/salud` → la
   misma respuesta.
3. **Clave compartida:** desde cualquier equipo (cambia la clave y el dominio):
   ```bash
   curl -X POST https://<dominio>.ngrok-free.app/led \
        -H "X-Clave-Led: <LED_CLAVE>" -H "Content-Type: application/json" \
        -d '{"indice":0,"colorHex":"#00FF00","accion":"encender"}'
   ```
   Debe encender la primera caja y responder `"confirmado":true`. Con `401` las claves no coinciden.
   Apágala con el mismo comando y `"accion":"apagar"`.
4. **API:** `curl https://<app>.up.railway.app/salud` → `{"estado":"ok",...}`.
5. **Búsqueda web:** en la web del taller, localiza `FLT-001`. Si sale «El indicador LED no
   respondió», revisa `LED_URL` y `LED_CLAVE` en Railway. A los 30 s el LED se apaga solo.
6. **Alexa:** paso 7 de la sección 3. Si el simulador dice que hubo un problema con la respuesta
   de la skill, abre los *Deploy Logs* de Railway: «Petición de Alexa rechazada» indica que no
   coincide `ALEXA_SKILL_ID` o el endpoint tiene una URL distinta.

## 5. Problemas frecuentes

| Síntoma | Causa probable |
|---|---|
| Alexa: «Hubo un problema con la respuesta de la skill solicitada» | Endpoint mal escrito (falta `/alexa`), API dormida o caída, o `ALEXA_SKILL_ID` distinto |
| La web dice «El indicador LED no respondió» siempre | `LED_URL` mal, túnel de ngrok caído, `LED_CLAVE` distinta, o la Raspberry sin red |
| El LED se enciende pero no se apaga solo | `PLANIFICADOR_ACTIVO` en `0`, o Railway reinició la API (el plazo vuelve a contar) |
| Responde lento la primera vez del día | Railway o Supabase despertando; el monitor de `/salud` (fase 7) lo evita |
| `curl` al dominio de ngrok devuelve una página HTML | Falta la cabecera `ngrok-skip-browser-warning` (la API ya la manda) o el túnel apunta a otro puerto |

## 6. Qué no se configura

- No se crea una función en AWS Lambda ni se usa *Alexa-hosted*: la skill vive en `POST /alexa` de
  la API.
- No se abre ningún puerto en el router del laboratorio: ngrok sale desde la Raspberry.
- **ngrok nunca se inicia a mano** (regla del grupo): lo arranca systemd (fase 7).
- No hay vinculación de cuentas (*Account Linking*): la voz no pide usuario; Amazon la autentica por
  la firma de cada petición.

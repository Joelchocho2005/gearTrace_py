# Despliegue de GearTrace, paso a paso

Guía completa para poner GearTrace en producción con planes gratuitos. Sigue el orden: cada paso
usa datos del anterior.

```
Navegador ──HTTPS──> Vercel: geartrace_web (única interfaz: los 6 módulos)
                         │ API_URL (HTTPS, servidor a servidor: no hace falta CORS)
Amazon Echo ─> Alexa Cloud ─HTTPS─> /alexa
                         ▼
                  Railway: geartrace_api ──sslmode=require──> Supabase: PostgreSQL (seg, cli, inv, ser, aba, fin)
                         │ HTTPS + X-Clave-Led
                         ▼
                  ngrok (dominio fijo) ──túnel──> Raspberry Pi 4: geartrace_led.py (127.0.0.1:8100) ──GPIO 18──> tira WS2812B
GitHub Actions ──pg_dump diario──> artefacto de 7 días
```

| # | Destino | Qué queda | Tiempo aprox. |
|---|---|---|---|
| 0 | Tu PC | Código en GitHub y secretos generados | 10 min |
| 1 | Supabase | Base con los 6 esquemas, RLS y usuarios | 15 min |
| 2 | GitHub Actions | Respaldo diario | 5 min |
| 3 | Railway | API pública `https://<app>.up.railway.app` | 15 min |
| 4 | Raspberry Pi | Tira LED + túnel `https://<dominio>.ngrok-free.app` | 40 min |
| 5 | Vercel | Web del taller `https://<proyecto>.vercel.app` | 10 min |
| 6 | Alexa | Skill «gear trace» en modo desarrollo | 20 min |
| 7 | Todo | Prueba de punta a punta | 10 min |
| 8 | PC + Raspberry + Echo | Modo autónomo, sin Railway, Vercel ni Supabase (usa la Raspberry de la sección 4) | 40 min la primera vez; 5 min después |

Anota cada valor en la **hoja de valores** del final a medida que lo obtengas. **Nunca** subas esos
valores al repositorio: solo van en los paneles de cada servicio (y en `.env`, que está en `.gitignore`).

---

## 0. Preparación (en tu PC)

### 0.1 Cuentas (todas gratis)
- GitHub (el repositorio `gearTrace_py`).
- Supabase: <https://supabase.com> (entra con GitHub).
- Railway: <https://railway.com> (entra con GitHub).
- Vercel: <https://vercel.com> (entra con GitHub).
- ngrok: <https://dashboard.ngrok.com/signup>.
- Amazon Developer: <https://developer.amazon.com/alexa/console/ask> (la **misma** cuenta de Amazon del Echo).

### 0.2 Código actualizado en GitHub
Railway y Vercel construyen desde GitHub, así que lo que no esté subido no existe para ellos.

```bash
cd ~/Documentos/UNIVERSIDAD/SEMESTRE\ 6/ISOFT/GearTrace_python
git status            # debe decir "nothing to commit"
git push origin main
```

### 0.3 Secretos
```bash
# JWT_SECRETO (firma de las sesiones). Guárdalo en la hoja de valores.
python3 -c "import secrets; print(secrets.token_urlsafe(48))"
```
`LED_CLAVE` la genera la Raspberry en el paso 4.

---

## 1. Supabase (base de datos)

### 1.1 Crear el proyecto
1. <https://supabase.com/dashboard> → **New project**.
2. *Name*: `geartrace`. *Database Password*: pulsa **Generate a password** y guárdala (hoja de valores).
3. *Region*: **East US (North Virginia)**, la misma zona que Railway en el paso 3, para que la latencia sea menor.
4. **Create new project** y espera a que diga *Healthy* (1-2 min).

### 1.2 Cadena de conexión
1. Botón **Connect** (barra superior del proyecto) → pestaña **Connection String**.
2. *Type*: **URI**. *Method*: **Session pooler** (es el que funciona por IPv4, como Railway y tu PC).
3. Copia la URI. Tiene esta forma (la región puede decir `aws-0` o `aws-1`):
   ```
   postgresql://postgres.<ref>:[YOUR-PASSWORD]@aws-0-us-east-1.pooler.supabase.com:5432/postgres
   ```
4. Reemplaza `[YOUR-PASSWORD]` por la contraseña. Si la contraseña tiene símbolos, codifícala:
   `python3 -c "import urllib.parse; print(urllib.parse.quote('LA_CLAVE', safe=''))"`.
5. Arma las **dos** variantes y anótalas:
   - `DATABASE_URL` (API, SQLAlchemy + psycopg 3): cambia el comienzo por `postgresql+psycopg://` y
     agrega `?sslmode=require` al final.
     `postgresql+psycopg://postgres.<ref>:<CLAVE>@aws-0-us-east-1.pooler.supabase.com:5432/postgres?sslmode=require`
   - `SUPABASE_DB_URL` (respaldo con pg_dump): igual pero **sin** `+psycopg`.
     `postgresql://postgres.<ref>:<CLAVE>@aws-0-us-east-1.pooler.supabase.com:5432/postgres?sslmode=require`

### 1.3 Crear esquemas, tablas, RLS y usuarios (desde tu PC)
Las migraciones de Alembic crean los 6 esquemas y las 35 tablas (`0001`, `0002`), el trigger que hace
inalterable `seg.registro_auditoria` (`0003`), las FK en cascada del pedido (`0004`) y **RLS en todas las
tablas** (`0005`), y la fecha de encendido del indicador LED (`0006`). `datos_demo.py` carga roles, permisos,
un usuario por rol y los datos de demostración; si la base ya existía, solo agrega los permisos que falten.

Con `GEARTRACE_ENTORNO=produccion` **no** se usan las contraseñas de demostración del repositorio: cada
usuario recibe la que pongas en `CLAVE_INICIAL_<USUARIO>` o una aleatoria, que se muestra **una sola vez**.

```bash
cd ~/Documentos/UNIVERSIDAD/SEMESTRE\ 6/ISOFT/GearTrace_python
source .venv/bin/activate
export DATABASE_URL='postgresql+psycopg://postgres.<ref>:<CLAVE>@aws-0-us-east-1.pooler.supabase.com:5432/postgres?sslmode=require'
export GEARTRACE_ENTORNO=produccion
# Opcional: elige tú las contraseñas (si no, se generan). Usuarios: gerente, mecanico, bodeguero, contador, cliente, proveedor
export CLAVE_INICIAL_GERENTE='...'  CLAVE_INICIAL_MECANICO='...'  CLAVE_INICIAL_BODEGUERO='...'  CLAVE_INICIAL_CONTADOR='...'
herramientas/iniciar_bd.sh
```
Salida esperada: `Running upgrade ... -> 0006`, la lista «Usuarios creados (anote estas contraseñas...)» y
`Datos de demostración listos en postgresql+psycopg://postgres.<ref>:***@...`. **Copia las contraseñas
ahora** a la hoja de valores. Luego cierra la terminal (o `unset DATABASE_URL GEARTRACE_ENTORNO`) para que
tu PC vuelva a usar la base local del `.env`.

### 1.4 Verificar
En Supabase → **SQL Editor** → *New query*:
```sql
-- 35 filas, todas con rowsecurity = true
SELECT schemaname, tablename, rowsecurity FROM pg_tables
WHERE schemaname IN ('seg','cli','inv','ser','aba','fin') ORDER BY 1, 2;

SELECT count(*) FROM seg.usuario;          -- 6
SELECT version_num FROM public.alembic_version;   -- 0006
```
En **Project Settings → Data API → Exposed schemas** deja solo `public` (no agregues `seg`, `inv`...):
GearTrace no usa la API REST de Supabase; solo la API de Railway se conecta, como `postgres`.

### 1.5 (Opcional) Base de pruebas
Las pruebas `pytest -m postgres` **borran** la base que apuntan. Para correrlas contra Supabase, crea un
**segundo** proyecto (el plan gratis permite 2) y pon su URI (con `+psycopg` y `sslmode`) en
`DATABASE_URL_PRUEBAS` del `.env` de tu PC. Nunca uses la URI de producción ahí.
```bash
pytest -q -m postgres
```

> Plan gratis: Supabase pausa un proyecto tras 7 días sin actividad. Si pasa, entra al panel y pulsa
> **Restore project** (los datos se conservan).

---

## 2. GitHub Actions (respaldo diario, RNF-STO-01)

El flujo `.github/workflows/respaldo.yml` hace `pg_dump` de los 6 esquemas todos los días a las 03:00
(hora de Ecuador) y lo guarda 7 días como artefacto.

1. GitHub → repositorio `gearTrace_py` → **Settings → Secrets and variables → Actions → New repository secret**.
2. *Name*: `SUPABASE_DB_URL`. *Secret*: la variante **sin** `+psycopg` del paso 1.2. **Add secret**.
3. **Actions** → *Respaldo diario de Supabase* → **Run workflow** (prueba manual).
4. Al terminar en verde, abre la ejecución: en *Artifacts* aparece `geartrace-AAAA-MM-DD.dump`.

Restaurar (prueba de recuperación ≤ 1 h; hazla contra el proyecto de **pruebas**, no el de producción):
```bash
# Descarga y descomprime el artefacto; luego:
pg_restore --clean --if-exists --no-owner --no-privileges -d '<SUPABASE_DB_URL del proyecto de pruebas>' geartrace-AAAA-MM-DD.dump
```
> GitHub desactiva los flujos programados tras 60 días sin actividad en el repositorio; si pasa, actívalo
> otra vez en la pestaña Actions.

---

## 3. Railway (API, geartrace_api)

Lo que ya está en el repositorio:
- `geartrace_api/.python-version` → Python 3.13.
- `geartrace_api/requirements.txt` → dependencias.
- `geartrace_api/railpack.json` → Pango, HarfBuzz y la fuente DejaVu, que WeasyPrint necesita para los PDF.
- `geartrace_api/railway.toml`:
  - antes de cada despliegue: `python -m alembic upgrade head`;
  - arranque: `uvicorn main:app --host 0.0.0.0 --port $PORT`;
  - chequeo de salud: `/salud`;
  - una sola réplica.

### 3.1 Crear el servicio
1. <https://railway.com/dashboard> → **New Project → Deploy from GitHub repo**. Autoriza a Railway a ver
   `gearTrace_py` si te lo pide y elígelo. Se crea un servicio (el primer build puede fallar: es normal,
   aún no sabe que la API está en una subcarpeta).
2. Entra al servicio → **Settings**:
   - **Source → Root Directory**: `/geartrace_api`
   - **Config-as-code → Railway Config File**: `/geartrace_api/railway.toml` (la ruta es absoluta desde
     la raíz del repositorio; Railway no la busca dentro del Root Directory).
   - **Deploy → Region**: *US East (Virginia)* (cerca de Supabase).
   - **Deploy → Serverless (App Sleeping)**: **desactivado**. El Planificador apaga los LED desde dentro del
     proceso; si la API duerme, no corre.

### 3.2 Variables
Servicio → **Variables → Raw Editor**, pega y completa (no definas `PORT`: Railway la pone sola):
```
DATABASE_URL=postgresql+psycopg://postgres.<ref>:<CLAVE>@aws-0-us-east-1.pooler.supabase.com:5432/postgres?sslmode=require
JWT_SECRETO=<el del paso 0.3>
JWT_HORAS_SESION=8
LED_TIEMPO_ESPERA_SEG=2
TARIFA_HORA_MANO_OBRA=15.00
ALEXA_VERIFICAR_FIRMA=1
PLANIFICADOR_ACTIVO=1
GEARTRACE_ENTORNO=produccion
```
`LED_URL` y `LED_CLAVE` se agregan en el paso 4.8 y `ALEXA_SKILL_ID` en el 6.4. **No** las crees vacías
mientras tanto: mientras no existan, la búsqueda funciona y avisa «El indicador LED no respondió».

**Update Variables** → Railway despliega de nuevo.

### 3.3 Dominio público
**Settings → Networking → Public Networking → Generate Domain**. Si pide el puerto, acepta el que propone
(es el de `$PORT`, normalmente 8080). Anota `https://<app>.up.railway.app`.

### 3.4 Verificar
- **Deployments**: el último debe quedar *Active*. En los registros del *pre-deploy* aparecen las migraciones
  de Alembic (o nada si ya estaba en 0006) y en *Deploy Logs*: `Uvicorn running on http://0.0.0.0:...`.
- Desde tu PC:
```bash
curl https://<app>.up.railway.app/salud
# {"estado":"ok"}

curl -X POST https://<app>.up.railway.app/seg/sesion -H 'Content-Type: application/json' \
     -d '{"nombreUsuario":"gerente","contrasena":"<la de la hoja de valores>"}'
# Debe traer un "token". Con una clave errónea: "vista":"mostrarErrorAutenticacion"
```
Si el build falla por WeasyPrint (`cannot load library 'pango'`): agrega la variable
`RAILPACK_DEPLOY_APT_PACKAGES=libpango-1.0-0 libpangoft2-1.0-0 libharfbuzz-subset0 fonts-dejavu-core`
y vuelve a desplegar.

> Plan gratis de Railway: revisa el consumo en **Usage**. Si se agota el crédito del mes, el servicio se
> detiene hasta el mes siguiente.

---

## 4. Raspberry Pi 4 (Controlador de Tira LED)

Queda así:
- `geartrace_led.py` escucha **solo** en `127.0.0.1:8100`.
- La API de Railway llega a él por un túnel de ngrok con dominio fijo y la cabecera `X-Clave-Led`.
- La Raspberry no abre ningún puerto del router.
- Tres unidades de systemd la mantienen viva:
  - `geartrace-led.service`: el servicio LED;
  - `geartrace-ngrok.service`: el túnel;
  - `geartrace-ngrok-vigia.timer`: cada 2 min revisa ambos y los reinicia si no responden.

### 4.1 Sistema operativo con Python 3.13
1. En tu PC, **Raspberry Pi Imager** → *Device*: Raspberry Pi 4 → *OS*: **Raspberry Pi OS (64-bit)**, la
   versión actual basada en Debian 13 «Trixie», que trae Python 3.13 (la anterior, «Bookworm», trae 3.11).
2. Antes de grabar, **Edit settings**: hostname `geartrace`, usuario y contraseña, Wi-Fi del taller, zona
   `America/Guayaquil`; en *Services*, **Enable SSH**.
3. Graba la microSD, ponla en la Raspberry y enciéndela.
4. Desde tu PC:
```bash
ssh <usuario>@geartrace.local
sudo apt update && sudo apt full-upgrade -y
python3 --version        # debe decir Python 3.13.x
```
Si dice 3.11 (imagen Bookworm), lo más simple es grabar la imagen Trixie. Alternativa sin regrabar:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
~/.local/bin/uv python install 3.13
# y en el paso 4.6 agrega: PYTHON=$(~/.local/bin/uv python find 3.13)
```

### 4.2 Cableado (con la Raspberry **apagada** y desenchufada)

| Tira WS2812B (lado de la flecha que entra, «DIN») | Raspberry Pi 4 | Pin físico |
|---|---|---|
| **5V** (cable rojo) | 5V | **2** |
| **GND** (blanco o negro) | GND | **6** |
| **DIN** (verde) | GPIO 18 (PWM0), **con una resistencia de 330 Ω en serie** | **12** |

- Pin 1 es el de la esquina con la marca cuadrada, junto a la ranura de la microSD; los pines pares (2, 4,
  6...) están en la fila del borde de la placa. El pin 12 está en esa fila, 6.º desde la esquina.
- La tira tiene 5 LED: el **0** es el más cercano al cable y corresponde a la caja A (índices 0 a 4).
- Con 5 LED y brillo 64/255 (por defecto), el pin de 5V de la Raspberry alcanza. Recomendado: un
  condensador de 1000 µF (≥ 6,3 V) entre 5V y GND junto a la tira.
- Si los colores parpadean o salen mal, pon un adaptador de nivel 3,3 V → 5 V (74AHCT125) en DIN.
- `instalar.sh` apaga el audio analógico (`dtparam=audio=off` en `/boot/firmware/config.txt`), porque usa
  el mismo PWM que el GPIO 18.

### 4.3 ngrok: authtoken y dominio fijo
1. <https://dashboard.ngrok.com> → **Getting Started → Your Authtoken** → copia el token.
2. **Universal Gateway → Domains**: la cuenta gratis tiene **un** dominio fijo (termina en `.ngrok-free.app`
   o `.ngrok-free.dev`). Si no aparece, pulsa **+ New Domain** / *Create Domain*. Cópialo **sin** `https://`.

### 4.4 Llevar el código a la Raspberry
Si el repositorio es público:
```bash
sudo apt install -y git
git clone https://github.com/Joelchocho2005/gearTrace_py.git ~/gearTrace_py
```
Si es privado, cópialo desde tu PC (solo hace falta esto):
```bash
# en tu PC, desde la carpeta del proyecto
ssh <usuario>@geartrace.local 'mkdir -p ~/gearTrace_py'
scp -r geartrace_led raspberry <usuario>@geartrace.local:~/gearTrace_py/
```

### 4.5 Instalar (una sola orden)
```bash
cd ~/gearTrace_py
sudo NGROK_AUTHTOKEN='<authtoken>' NGROK_DOMINIO='<dominio>.ngrok-free.app' raspberry/instalar.sh
```
Hace, en orden:
1. Paquetes del sistema.
2. Comprueba Python 3.13.
3. Apaga el audio analógico.
4. Copia `geartrace_led.py` y los scripts a `/opt/geartrace_led` y crea su `.venv` con FastAPI, Uvicorn y `rpi_ws281x`.
5. Crea `/opt/geartrace_led/.env` (permisos 600) con `LED_HOST=127.0.0.1` y una `LED_CLAVE` aleatoria.
6. Instala ngrok desde su repositorio oficial y guarda el authtoken en `/opt/geartrace_led/ngrok.yml`.
7. Instala y arranca los servicios de systemd.

Al final muestra:
```
Listo. Variables para Railway (servicio de la API):
  LED_URL=https://<dominio>.ngrok-free.app
  LED_CLAVE=<clave>
```
Anótalas. Si el paso 3 dijo «REINICIE al terminar»: `sudo reboot` y vuelve a entrar por ssh.

`led_local.db` (tablas `estado_led`, `comando_led`, `configuracion`) la crea el servicio al arrancar, en
`/opt/geartrace_led/led_local.db`.

### 4.6 Verificar en la Raspberry
```bash
systemctl status geartrace-led geartrace-ngrok --no-pager     # ambos "active (running)"
systemctl list-timers geartrace-ngrok-vigia.timer             # próxima ejecución en ≤ 2 min
curl http://127.0.0.1:8100/salud                              # {"estado":"ok","simulado":false}
journalctl -u geartrace-led -n 20 --no-pager
```

### 4.7 Verificar desde tu PC (a través del túnel)
```bash
curl -H 'ngrok-skip-browser-warning: 1' https://<dominio>.ngrok-free.app/salud
# {"estado":"ok","simulado":false}

# Enciende la caja A (índice 0) en naranja; debe responder "confirmado": true y el LED encenderse
curl -X POST https://<dominio>.ngrok-free.app/led \
  -H 'Content-Type: application/json' -H 'ngrok-skip-browser-warning: 1' -H 'X-Clave-Led: <LED_CLAVE>' \
  -d '{"indice":0,"colorHex":"#F97316","accion":"encender"}'

# Apágala
curl -X POST https://<dominio>.ngrok-free.app/led \
  -H 'Content-Type: application/json' -H 'ngrok-skip-browser-warning: 1' -H 'X-Clave-Led: <LED_CLAVE>' \
  -d '{"indice":0,"colorHex":"#000000","accion":"apagar"}'

# Sin la clave → 401 (nadie más puede mover la tira)
curl -s -o /dev/null -w '%{http_code}\n' -X POST https://<dominio>.ngrok-free.app/led \
  -H 'Content-Type: application/json' -H 'ngrok-skip-browser-warning: 1' -d '{"indice":0,"colorHex":"#F97316","accion":"encender"}'
```

### 4.8 Conectar Railway con la Raspberry
Railway → servicio de la API → **Variables** → agrega:
```
LED_URL=https://<dominio>.ngrok-free.app
LED_CLAVE=<la LED_CLAVE que mostró instalar.sh>
```
(`LED_URL` sin `/led` al final.) Railway despliega de nuevo.

### 4.9 Mantenimiento
```bash
# Actualizar el servicio LED después de cambios en el repositorio
cd ~/gearTrace_py && git pull && sudo raspberry/instalar.sh
# Bitácora de órdenes recibidas
sudo apt install -y sqlite3
sudo sqlite3 /opt/geartrace_led/led_local.db 'SELECT * FROM comando_led ORDER BY 1 DESC LIMIT 10;'
# Ver la clave otra vez
sudo grep LED_CLAVE /opt/geartrace_led/.env
```

---

## 5. Vercel (web del taller, geartrace_web)

Es el **único** cliente de la API: las pantallas de los 6 módulos (hoy, los 4 casos de uso). El navegador
solo habla con Vercel; Vercel llama a Railway desde el servidor por `API_URL`, así que no hace falta CORS
ni rewrites. `geartrace_web/.python-version` fija Python 3.13, `requirements.txt` las dependencias y
`vercel.json` solo excluye `__pycache__`.

### 5.1 Borrar el proyecto anterior
<https://vercel.com/dashboard> → el proyecto viejo de GearTrace, si existe, → **Settings → General** →
al final, **Delete Project** → escribe el nombre para confirmar.

### 5.2 Crear el proyecto nuevo
1. **Add New… → Project** → *Import Git Repository* → `gearTrace_py` → **Import**.
2. *Project Name*: `geartrace` (será `https://geartrace.vercel.app` si está libre).
3. **Root Directory** → *Edit* → elige `geartrace_web` → *Continue*.
4. *Framework Preset*: **FastAPI** (lo detecta por `app.py` con la variable `app`; si muestra *Other*,
   cámbialo a FastAPI).
5. *Build and Output Settings*: deja todo **vacío / por defecto** (no hay build ni carpeta de salida: es
   una función de Python; Vercel instala `requirements.txt` solo).
6. **Environment Variables** (para *Production* y *Preview*):
   ```
   API_URL=https://<app>.up.railway.app
   GEARTRACE_ENTORNO=produccion
   ```
   (`API_URL` sin barra al final. `produccion` marca las cookies de sesión como Secure.)
7. **Deploy**.

### 5.3 Verificar
1. Abre `https://<proyecto>.vercel.app` → redirige a **Iniciar sesión**.
2. Entra como `gerente` (contraseña de la hoja de valores) → el menú muestra los 4 casos de uso.
3. Entra como `contador` → va directo a *Emitir factura interna*.
4. En el celular (ancho 320-400 px) la página no tiene scroll horizontal y el menú se abre con su botón.

Si la página dice que la API no responde: revisa `API_URL` (Settings → Environment Variables; tras cambiarla,
**Deployments → ⋯ → Redeploy**) y que `https://<app>.up.railway.app/salud` responda.

---

## 6. Alexa (Intérprete de Voz, IVoz)

El modelo de interacción y el manejador ya existen:
- `geartrace_api/alexa/modelo-interaccion.json`: el modelo de interacción.
- `geartrace_api/geartrace/interprete_voz/`: el manejador.
- `POST /alexa`: entra por `InBoundInterpreteVoz.recibirComandoVoz`, sigue por `ControladorLocalizarArticulo.procesarComandoVoz` y responde con `OutBoundInterpreteVoz.enviarConfirmacionVoz`. Es el mismo flujo que la web: enciende el LED de la caja.

La skill **no se publica**: queda en modo desarrollo (regla del proyecto).

### 6.1 Crear la skill
<https://developer.amazon.com/alexa/console/ask> → **Create Skill**:
- *Skill name*: `GearTrace` · *Primary locale*: **Spanish (US)**.
- Experiencia *Other* → modelo **Custom** → hosting **Provision your own** → plantilla **Start from Scratch** → **Create Skill**.

### 6.2 Modelo de interacción
- *Build → Interaction Model → JSON Editor*: borra todo y pega el contenido de `geartrace_api/alexa/modelo-interaccion.json` → **Save**.
- Queda así:
  - Nombre de invocación: **gear trace**.
  - Intent `LocalizarArticuloIntent`, con el slot `pieza` de tipo `AMAZON.SearchQuery` y frases como «dónde está el {pieza}», «en qué caja está {pieza}», «busca {pieza}».
  - Los intents de Amazon: ayuda, cancelar, parar, inicio y no reconocido.

### 6.3 Endpoint
*Build → Endpoint*:
- **HTTPS** → *Default Region*: `https://<app>.up.railway.app/alexa`
- Certificado: **«My development endpoint is a sub-domain of a domain that has a wildcard certificate from
  a certificate authority»** (Railway usa un certificado `*.up.railway.app`). **Save**.

Seguridad, ya resuelta en el código:
- `ask-sdk-webservice-support` valida cada petición en `interprete_voz/rutas.py`:
  - que la URL `SignatureCertChainUrl` sea `https://s3.amazonaws.com/echo.api/...`;
  - la cadena del certificado de Amazon y la firma `Signature-256` del cuerpo;
  - que la petición tenga menos de 150 s.
- Una petición inválida recibe 400 y no toca el inventario.
- `ALEXA_VERIFICAR_FIRMA=1` en Railway; **nunca 0** en producción.

### 6.4 Id de la skill
Lista de skills → bajo *GearTrace*, **Copy Skill ID** (`amzn1.ask.skill.…`) → Railway → Variables →
`ALEXA_SKILL_ID=<id>`. Con eso la API rechaza peticiones de cualquier otra skill.

### 6.5 Construir y probar
1. **Build Skill** y espera a que termine sin errores.
2. Pestaña **Test** → *Skill testing is enabled in*: **Development**.
3. En el simulador, escribe:
   - `abre gear trace` → «Bienvenido a GearTrace. ¿Qué pieza quieres localizar?»
   - `dónde está el filtro de aceite` → estante y caja; **la tira enciende la caja** y a los 30 s se apaga sola.
   - `pregunta a gear trace dónde están las pastillas de freno` → ubicación con aviso «Inventario crítico».
   - `pregunta a gear trace dónde está el turbo` → no encontrado.
4. **Echo real**: misma cuenta de Amazon; en la app Alexa → Dispositivos → el Echo → *Idioma*: **Español (Estados
   Unidos)**. Di «Alexa, abre gear trace».

**Vinculación de cuenta (Account Linking): no se usa.** La voz no actúa como un usuario de GearTrace;
Amazon autentica cada petición con su firma, la API la verifica, y la búsqueda queda en la auditoría.
**No** completes *Distribution* ni *Certification*. Para usar la skill desde otra cuenta de Amazon:
*Test → Beta test* (opcional).

---

## 7. Prueba de punta a punta (checklist final)

| # | Prueba | Resultado esperado |
|---|---|---|
| 1 | `curl https://<app>.up.railway.app/salud` | `{"estado":"ok"}` |
| 2 | `curl -H 'ngrok-skip-browser-warning: 1' https://<dominio>/salud` | `"simulado": false` |
| 3 | Web → `mecanico` → *Localizar artículo* → «filtro de aceite» | Estante y caja A; la barra dice «Raspberry conectada»; **el LED 0 se enciende**; a los 30 s se apaga |
| 4 | Igual con «pastillas» | Aviso «Inventario crítico» |
| 5 | `sudo systemctl stop geartrace-led` en la Raspberry y buscar otra vez | Ubicación + «El indicador LED no respondió» en ≤ 2 s. Luego `sudo systemctl start geartrace-led` |
| 6 | Web → `gerente` → *Registrar orden de trabajo* → `PBA-5678` | Orden `OT-2026-NNN` en «En Diagnóstico» |
| 7 | Web → `bodeguero` → *Crear pedido de reposición* → emitir → **Imprimir PDF** | Pedido «Generado» y PDF descargado (WeasyPrint en Railway) |
| 8 | Web → `contador` → *Emitir factura interna* → `OT-2026-001` → **Descargar PDF** | Comprobante «Pendiente de Cobro» y PDF |
| 9 | Supabase SQL: `SELECT accion, "fechaHora" FROM seg.registro_auditoria ORDER BY 2 DESC LIMIT 5;` | Las acciones anteriores registradas |
| 10 | Echo: «Alexa, pregunta a gear trace dónde está el filtro de aceite» | Respuesta hablada y LED encendido |
| 11 | GitHub → Actions → *Respaldo diario* → Run workflow | Artefacto `.dump` |
| 12 | Desconectar y reconectar la Raspberry de la corriente | En ≤ 2 min vuelven LED y túnel solos (prueba 2 otra vez) |

### Medir los tiempos en producción (RNF-PER-01)
Con todo encendido, desde tu PC (enciende el LED de verdad y lo apaga al final):
```bash
python herramientas/medir_produccion.py --api https://<tu-api>.up.railway.app --usuario bodeguero --contrasena '<clave>'
```
Debe terminar con `RNF-PER-01: CUMPLE` (Localizar + LED en ≤ 2 s) y deja `informes/datos/RNF-PER-01-produccion.json`.
Las alertas diarias de inventario crítico y de entregas retrasadas aparecen en *Deploy Logs* de Railway con
el texto `Inventario crítico:` o `Entrega retrasada:`.

### Problemas frecuentes

| Síntoma | Causa probable | Solución |
|---|---|---|
| Railway: *Healthcheck failed* | Falta una variable (p. ej. `DATABASE_URL`), o la migración falló | *Deploy Logs*; revisa las variables del paso 3.2 |
| Railway: `could not translate host name` / timeout a Supabase | URI de conexión directa (`db.<ref>.supabase.co`, solo IPv6) | Usa la del **Session pooler** (`pooler.supabase.com:5432`) |
| Web: «El indicador LED no respondió» siempre | `LED_URL`/`LED_CLAVE` mal en Railway, túnel caído o Raspberry sin red | Pruebas 4.7; `journalctl -u geartrace-ngrok -n 50` |
| `curl` al dominio de ngrok devuelve HTML | Falta la cabecera `ngrok-skip-browser-warning` (la API ya la manda) | Agrégala al `curl` |
| La tira no enciende pero `/led` confirma | Cableado (DIN al pin 12, GND común) o audio sin apagar | Revisa 4.2 y reinicia |
| Alexa: «Hubo un problema con la respuesta de la skill» | Endpoint mal escrito, `ALEXA_SKILL_ID` de otra skill o API dormida | *Deploy Logs* de Railway: «Petición de Alexa rechazada» |
| La web pide iniciar sesión a cada rato | Cambió `JWT_SECRETO` o expiró la sesión (`JWT_HORAS_SESION`) | Normal tras cambiar el secreto: volver a entrar |

---

## 8. Modo autónomo: PC + Raspberry + Echo (sin Railway, Vercel ni Supabase)

Para la presentación en vivo o para montarlo rápido en cualquier lugar. **No depende de las secciones 1, 2,
3, 5**: el PC hace de servidor (API, web y base de datos), la Raspberry se queda como la dejó la sección 4
(servicio LED + su túnel de ngrok) y el Echo habla con la API del PC por un segundo túnel de ngrok. El código es
el mismo; solo cambian variables de entorno.

```
Navegador ──> PC: geartrace_web :3000 ──> PC: geartrace_api :8000 ──> PC: PostgreSQL local :5434
                                             ▲            │ HTTPS + X-Clave-Led
Echo ─> Alexa Cloud ─HTTPS─> ngrok del PC ───┘            ▼
        (cuenta ngrok 2)                     ngrok de la Raspberry (cuenta ngrok 1) ──> geartrace_led.py ──GPIO 18──> tira
```

Como todo pasa por ngrok, **el PC, la Raspberry y el Echo no tienen que estar en la misma red**: cada uno solo
necesita Internet (la web en `localhost:3000` no lo necesita).

| # | Dónde | Qué | Primera vez | Las siguientes |
|---|---|---|---|---|
| 8.1 | Red | Internet para los tres equipos | 2 min | 1 min |
| 8.2 | Raspberry | Comprobar el servicio LED y su túnel | 2 min | 0 (arranca sola) |
| 8.3 | PC | API, web y base local con `./levantar.sh` | 10 min | 1 min |
| 8.4 | PC | ngrok (segunda cuenta) para Alexa | 5 min | 1 min |
| 8.5 | Echo y Alexa | Echo con tu cuenta y skill apuntando al PC | 20 min | 0 |

**¿Y la base en Supabase?** No hace falta. `levantar.sh` crea un PostgreSQL local en el PC (sin sudo ni
Docker), aplica las migraciones y carga los datos de demostración en segundos. Supabase pide crear el proyecto,
copiar la cadena del pooler y migrar en remoto (unos 15 min, sección 1). Si ya lo tienes y prefieres usarlo,
pon su `DATABASE_URL` en el `.env` del PC; lo demás es igual.

### 8.1 Red
Cualquier wifi con Internet sirve para los tres. **Ojo con el wifi de la universidad:** si pide usuario y
contraseña institucional (tipo eduroam) o abre una página de inicio de sesión, el Echo y la Raspberry no suelen
poder conectarse. En ese caso usa el **hotspot del celular, con datos** (una demo gasta pocos MB; instala las
dependencias del PC antes, en casa). Para agregar un wifi a la Raspberry:
`sudo nmcli dev wifi connect '<red>' password '<clave>'` (las redes quedan guardadas).

### 8.2 Raspberry (ya instalada en la sección 4)
No se cambia nada. Desde el PC comprueba que el túnel responde y anota la clave:
```bash
curl -H 'ngrok-skip-browser-warning: 1' https://<dominio-raspberry>.ngrok-free.app/salud   # {"estado":"ok","simulado":false}
ssh <usuario>@geartrace.local 'sudo grep LED_CLAVE /opt/geartrace_led/.env'                # o en la Raspberry con teclado
```
Si no responde: en la Raspberry, `systemctl status geartrace-led geartrace-ngrok --no-pager` (el vigía los
reinicia solo cada 2 min).

### 8.3 PC: API, web y base de datos
Requisitos, una sola vez: Python 3.13 y PostgreSQL (solo los binarios; no hace falta activar el servicio
del sistema).
```bash
sudo pacman -S python postgresql          # CachyOS/Arch (Ubuntu/Debian: sudo apt install python3.13 python3.13-venv postgresql)
```
Luego:
```bash
[ -f .env ] && cp .env .env.respaldo      # guarda tu .env de desarrollo, si tenías uno
cp .env.demo.ejemplo .env                 # completa LED_URL (dominio de la Raspberry) y LED_CLAVE
./levantar.sh
```
`levantar.sh` crea `.venv` e instala dependencias (la primera vez, unos minutos), genera `JWT_SECRETO`,
arranca PostgreSQL local en `127.0.0.1:5434`, migra, carga los datos de demostración y levanta la API
(`:8000`) y la web (`:3000`). Como `LED_URL` no es `127.0.0.1`, no levanta el LED simulado: comprueba la
Raspberry y muestra «Raspberry Pi: … responde». Usuarios: `gerente / Gerente#2026`, `mecanico / Mecanico#2026`,
`bodeguero / Bodeguero#2026`, `contador / Contador#2026`, `cliente / Cliente#2026`.

**Sin Raspberry** (plan B): `LED_URL=http://127.0.0.1:8100` y `levantar.sh` arranca el LED simulado
(registra en consola en vez de encender la tira).

### 8.4 PC: ngrok para Alexa (segunda cuenta)
Alexa solo llama a URL HTTPS públicas. La cuenta gratis de ngrok trae **un** dominio fijo y ya lo usa la
Raspberry, así que el PC usa **otra cuenta gratis de ngrok** (otro correo) con su propio dominio fijo
(*Universal Gateway → Domains*, como en 4.3).
```bash
# Una sola vez: instalar (CachyOS: paru -S ngrok, o el .tgz de https://ngrok.com/download) y el authtoken de la cuenta 2
ngrok config add-authtoken <AUTHTOKEN-CUENTA-2>

# Cada vez, en otra terminal:
ngrok http 8000 --url=https://<dominio-pc>.ngrok-free.app
curl -H 'ngrok-skip-browser-warning: 1' https://<dominio-pc>.ngrok-free.app/salud   # {"estado":"ok"}
```

### 8.5 Echo y Alexa
1. **Echo con tu cuenta.** La skill en desarrollo solo funciona en un Echo registrado con la **misma cuenta
   de Amazon** de la Alexa Developer Console. En la app Alexa del celular (con tu cuenta): *Dispositivos → + →
   Agregar dispositivo → Amazon Echo* y sigue los pasos (si el Echo estaba en otra cuenta, primero quítale el
   registro desde esa cuenta, o mantén pulsado el botón de acción ~25 s para restablecerlo). Luego, en
   *Dispositivos → el Echo → Idioma*: **Español (Estados Unidos)**.
2. **Skill.** Si no existe, haz 6.1 y 6.2. Después, *Build → Endpoint* → **HTTPS** →
   `https://<dominio-pc>.ngrok-free.app/alexa`, certificado **«… sub-domain of a domain that has a wildcard
   certificate …»** → **Save**. Como el dominio es fijo, se hace una vez.
3. **Copy Skill ID** → en el `.env` del PC, `ALEXA_SKILL_ID=amzn1.ask.skill.…`; deja `ALEXA_VERIFICAR_FIRMA=1`.
   Si `levantar.sh` estaba corriendo, Ctrl+C y `./levantar.sh`.
4. **Build Skill** → pestaña **Test** → *Development*. Prueba en el simulador «pregunta a gear trace dónde está
   el filtro de aceite» y luego en el Echo.

### 8.6 Guion de la demo
| # | Acción | Se ve |
|---|---|---|
| 1 | Web `http://localhost:3000` → `mecanico` → *Localizar artículo* → «filtro de aceite» | Estante y caja A, **LED 0 encendido**; a los 30 s se apaga |
| 2 | Igual con «pastillas» | Aviso «Inventario crítico» |
| 3 | «turbo» | «No encontrado», sin LED |
| 4 | Desconectar la Raspberry de Internet (o `sudo systemctl stop geartrace-led`) y buscar | Ubicación + «El indicador LED no respondió» en ≤ 2 s |
| 5 | «Alexa, pregunta a gear trace dónde está el filtro de aceite» | Respuesta hablada y LED encendido |
| 6 | OT, pedido de reposición (PDF) y factura interna | Como en la prueba de punta a punta (sección 7) |

Antes de empezar, `./levantar.sh --reiniciar-demo` deja la base local como recién creada. Si Alexa falla, la
búsqueda desde la web enciende el LED igual (núcleo del CU-INV-07). Si el paso 4 fue con `systemctl stop`,
vuelve con `sudo systemctl start geartrace-led`.

### 8.7 Alternativa: Raspberry en la misma red, sin su túnel
Si la Raspberry no tiene ngrok (o no quieres depender de él), puede escuchar en la red local:
`sudo MODO_LOCAL=1 raspberry/instalar.sh` (no pide cuenta de ngrok, detiene su túnel y muestra `LED_URL=http://<IP>:8100`
y `LED_CLAVE`). Exige que PC y Raspberry estén en la **misma red y que esta no aísle los equipos** (un hotspot del
celular sirve; el wifi de la universidad suele aislarlos). Para volver al túnel: `sudo raspberry/instalar.sh`.

### 8.8 Volver a producción (solo si ya tenías las secciones 1 a 6)
PC: Ctrl+C en `levantar.sh` y en ngrok, y `cp .env.respaldo .env`. Alexa Console → endpoint otra vez a
`https://<app>.up.railway.app/alexa` → **Save**. La Raspberry no cambia (si usaste 8.7, `sudo raspberry/instalar.sh`).

---

## Hoja de valores (llénala en papel o en un gestor de contraseñas; no en el repositorio)

| Valor | Dónde se obtiene | Dónde se usa |
|---|---|---|
| Contraseña de la base de Supabase | 1.1 | Dentro de `DATABASE_URL` y `SUPABASE_DB_URL` |
| `DATABASE_URL` (con `+psycopg`) | 1.2 | Railway (3.2); tu PC solo en 1.3 |
| `SUPABASE_DB_URL` (sin `+psycopg`) | 1.2 | Secreto de GitHub Actions (2) |
| Contraseñas de los 6 usuarios | 1.3 | Inicio de sesión en la web |
| `JWT_SECRETO` | 0.3 | Railway |
| `https://<app>.up.railway.app` | 3.3 | Vercel `API_URL` (5.2), endpoint de Alexa (6.3) |
| Authtoken de ngrok | 4.3 | Raspberry (`instalar.sh`) |
| Dominio fijo de ngrok | 4.3 | Raspberry; Railway `LED_URL` |
| `LED_CLAVE` | 4.5 (salida de `instalar.sh`) | Railway |
| `amzn1.ask.skill.…` | 6.4 | Railway `ALEXA_SKILL_ID` |
| `https://<proyecto>.vercel.app` | 5.2 | La dirección que usa el taller |

## Variables por lugar (resumen)

| Variable | Railway (API) | Vercel (web) | Raspberry (`/opt/geartrace_led/.env`) | GitHub (secreto) |
|---|---|---|---|---|
| `DATABASE_URL` | ✅ | | | |
| `JWT_SECRETO`, `JWT_HORAS_SESION` | ✅ | | | |
| `LED_URL` | ✅ `https://<dominio>` | | | |
| `LED_CLAVE` | ✅ | | ✅ (la misma) | |
| `LED_TIEMPO_ESPERA_SEG` | ✅ `2` | | | |
| `TARIFA_HORA_MANO_OBRA` | ✅ `15.00` | | | |
| `ALEXA_SKILL_ID`, `ALEXA_VERIFICAR_FIRMA=1` | ✅ | | | |
| `PLANIFICADOR_ACTIVO` | ✅ `1` | | | |
| `GEARTRACE_ENTORNO` | ✅ `produccion` | ✅ `produccion` | | |
| `API_URL` | | ✅ | | |
| `LED_HOST=127.0.0.1`, `LED_PUERTO`, `LED_SIMULADO=0`, `LED_BRILLO`, `LED_BD`, `NGROK_DOMINIO` | | | ✅ (las pone `instalar.sh`) | |
| `SUPABASE_DB_URL` | | | | ✅ |
| `PORT` | la pone Railway | | | |

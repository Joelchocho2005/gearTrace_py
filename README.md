# GearTrace

Sistema web de gestión logística para talleres mecánicos, con una maqueta Pick-to-Light
(Raspberry Pi 4 + tira WS2812B). Proyecto de Ingeniería de Software, Universidad de Cuenca.

Contexto y reglas del proyecto: [`CLAUDE.md`](CLAUDE.md). Dudas y desviaciones: [`PENDIENTES.md`](PENDIENTES.md).

**Cómo probarlo con el PC, la Raspberry Pi y Alexa (sin nube): [`PRUEBA-LOCAL.md`](PRUEBA-LOCAL.md).**

## Artefactos

| Carpeta | Qué es | Dónde corre | Puerto local |
|---|---|---|---|
| `geartrace_api/` | API REST (Controladores, Modelo, InBound/OutBound) | PC del taller (Alexa entra por ngrok) | 8000 |
| `geartrace_web/` | Front del taller (FastAPI + Jinja2 + HTMX, clases VistaX de todos los módulos) | PC del taller | 3000 |
| `geartrace_movil/` | PWA del cliente: `crear_app(["cli", "seg"])` + manifiesto, service worker e iconos | PC del taller | 3001 |
| `geartrace_escritorio/` | App del contador: `crear_app(["fin", "seg"])` en una ventana de pywebview | PC del taller | puerto libre |
| `geartrace_led/` | Controlador de Tira LED | Raspberry Pi (root, `raspberry/instalar.sh`) | 8100 |

Las pantallas son las de los 4 casos de uso (Localizar artículo, Registrar orden de trabajo, Crear pedido
de reposición y Emitir factura interna); el resto de Vistas del diagrama existen como clases, sin pantalla.

## Entorno de desarrollo

Requiere **Python 3.13** (el mismo de Railway, la Raspberry y Vercel).

```bash
# Linux / macOS
python3.13 -m venv .venv          # o: uv venv --python 3.13 .venv
source .venv/bin/activate
pip install -r requirements-dev.txt   # instala los tres requirements + pruebas
python -m playwright install chromium # solo para las pruebas de GUI (fase 4)
cp .env.ejemplo .env                  # completar JWT_SECRETO, etc.
```

En Windows (PowerShell): `py -3.13 -m venv .venv` y `.venv\Scripts\Activate.ps1`.

`rpi_ws281x` solo se instala en Linux ARM (Raspberry). En el PC el servicio LED corre con `LED_SIMULADO=1`.

## Levantar todo en desarrollo (un comando)

Un solo lanzador deja el proyecto corriendo: crea el `.venv` con Python 3.13 e instala dependencias
si faltan, crea `.env` (con `JWT_SECRETO`) si no existe, arranca el PostgreSQL local, aplica las
migraciones, carga los datos de demostración y levanta la API (:8000), el front (:3000) y el LED
simulado (:8100). Abre el navegador en http://localhost:3000. **Ctrl+C detiene todo.**

| Sistema | Cómo |
|---|---|
| Linux / macOS | `./levantar.sh` |
| Windows | doble clic en `levantar.bat` (o `levantar.bat` en una terminal) |
| Windows, como `.exe` | una vez: `herramientas\construir_exe.bat` → luego doble clic en `levantar_geartrace.exe` |
| VS Code | `Ctrl+Shift+P` → **Tasks: Run Task** → **Levantar todo (lanzador...)** |

Opciones: `--sin-bd` (no toca PostgreSQL ni migraciones), `--sin-demo`, `--sin-navegador`,
`--instalar` (reinstala `requirements-dev.txt`). Ejemplo: `./levantar.sh --sin-navegador`.

Requisitos que el lanzador no instala:
- **Python 3.13** (Windows: instalador de python.org con «Add python.exe to PATH», o el lanzador `py`).
- **PostgreSQL** (binarios `initdb`, `pg_ctl` y `psql`). Linux: paquete `postgresql`. Windows: instalador
  de postgresql.org; el lanzador busca `C:\Program Files\PostgreSQL\<versión>\bin` y crea su propio
  clúster en `%LOCALAPPDATA%\geartrace-pg` (en Linux, `~/.local/share/geartrace-pg`, el mismo de
  `pg_local.sh`), en el puerto de `DATABASE_URL` (5434). No usa ni modifica el servicio de PostgreSQL
  que traiga el instalador. Si `DATABASE_URL` apunta a Supabase, no arranca nada local.
- **PDF en Windows:** WeasyPrint necesita las bibliotecas de GTK/Pango (ver la guía de instalación de
  WeasyPrint para Windows). Sin ellas todo funciona menos la descarga de PDF.

El `.exe` se construye en Windows con PyInstaller (`herramientas\construir_exe.bat`) a partir de
`herramientas/levantar_desarrollo.py`, queda en la raiz del repositorio y no se sube a Git. Debe
estar dentro de la carpeta del proyecto: usa el `.venv` y los archivos del repositorio.

## Base de datos

PostgreSQL con un esquema real por módulo (`seg`, `cli`, `inv`, `ser`, `aba`, `fin`). En
producción es Supabase; en desarrollo, un PostgreSQL local. La conexión sale **solo** de
`DATABASE_URL` en `.env`, así que pasar a Supabase es cambiar esa URL.

```bash
herramientas/pg_local.sh iniciar   # PostgreSQL local propio (sin sudo ni Docker), muestra las URL
herramientas/iniciar_bd.sh         # alembic upgrade head + datos de demostración (idempotente)
```

`pg_local.sh` crea el clúster en `~/.local/share/geartrace-pg` (fuera del repositorio), escucha
solo en `127.0.0.1` y usa el puerto **5434** para no chocar con otro PostgreSQL del equipo; se
cambia con `PG_LOCAL_PUERTO=5440 herramientas/pg_local.sh iniciar` (y luego se copian a `.env`
las URL que muestra). También tiene `detener`, `estado` y `url`. Crea las bases `geartrace` y
`geartrace_pruebas` con el usuario `geartrace` (clave `geartrace`, solo local).

En desarrollo, `iniciar_bd.sh` muestra los usuarios de demostración, uno por rol (`gerente`,
`mecanico`, `bodeguero`, `contador`, `cliente`, `proveedor`), con contraseña `<Rol>#2026`, p. ej.
`Gerente#2026`. Para una migración nueva:
`cd geartrace_api && alembic revision --autogenerate -m "..."`.

## API REST (fases 3 y 5)

Cada ruta solo valida el token, arma el Controlador e invoca la operación del diagrama. La
respuesta JSON trae `"vista"`: la operación de la Vista que el cliente debe ejecutar. `"avisos"`
(cuando existe) son textos para `mostrarMensaje(texto)`. Autenticación: `Authorization: Bearer
<token>` (lo entrega `POST /seg/sesion`). Sin token o con la sesión cerrada → 401; rol sin
permiso → 403; ambos con `"vista": "mostrarMensaje"`. Documentación interactiva: `/docs`.

| Método y ruta | Acción de la Vista | Operación del Controlador | `vista` posibles |
|---|---|---|---|
| `POST /seg/sesion` | `VistaIniciarSesion.onIniciarSesionClick()` | `ControladorIniciarSesion.iniciarSesion()` | `null` (correcto) · `mostrarErrorAutenticacion` |
| `DELETE /seg/sesion` | `VistaCerrarSesion.onCerrarSesionClick()` | `ControladorCerrarSesion.cerrarSesion()` | `mostrarSesionCerrada` |
| `POST /inv/articulos/localizar` | `VistaLocalizarArticulo.onLocalizarArticuloClick()` | `ControladorLocalizarArticulo.localizarArticulo()` | `mostrarUbicacionExacta` · `mostrarMensaje` |
| `POST /inv/indicadores/{indiceLed}/confirmar-retiro` | `VistaApagarIndicadorLed.onConfirmarRetiroClick()` | `ControladorApagarIndicadorLed.confirmarRetiro()` | `mostrarIndicadorApagado` · `mostrarMensaje` |
| `POST /ser/ordenes/buscar-placa` | `VistaRegistrarOrdenTrabajo.onBuscarPlacaClick()` | `ControladorRegistrarOrdenTrabajo.buscarPlaca()` | `mostrarDatosVehiculoYMecanicos` · `mostrarAlertaOrden` |
| `POST /ser/ordenes` | `VistaRegistrarOrdenTrabajo.onConfirmarOrdenClick()` | `ControladorRegistrarOrdenTrabajo.confirmarOrden()` | `mostrarFichaOrdenCreada` · `mostrarAlertaOrden` |
| `POST /aba/pedidos` | `VistaCrearPedidoReposicion.onSeleccionarProveedorClick()` | `ControladorCrearPedidoReposicion.seleccionarProveedor()` | `mostrarCatalogo` · `mostrarAlertaPedido` |
| `POST /aba/pedidos/{codigoPedido}/lineas` | `VistaCrearPedidoReposicion.onAgregarArticuloClick()` | `ControladorCrearPedidoReposicion.agregarArticulo()` | `mostrarCatalogo` · `mostrarAlertaPedido` |
| `POST /aba/pedidos/{codigoPedido}/emitir` | `VistaCrearPedidoReposicion.onConfirmarEmitirPedidoClick()` | `ControladorCrearPedidoReposicion.confirmarEmitirPedido()` | `mostrarResumenPedido` · `mostrarAlertaPedido` |
| `GET /aba/pedidos/{codigoPedido}/pdf` | botón «Imprimir PDF» del resumen | infraestructura `aba/documento_pdf.py` (sin operación en el diagrama) | PDF · 404 `mostrarAlertaPedido` |
| `GET /fin/ordenes-pendientes` | `VistaEmitirFacturaInterna.onSolicitarOrdenesPendientesClick()` | `ControladorEmitirFacturaInterna.solicitarOrdenesPendientes()` | `mostrarOrdenesPendientes` |
| `POST /fin/ordenes-pendientes/seleccion` | `VistaEmitirFacturaInterna.onSeleccionarOrdenClick()` | `ControladorEmitirFacturaInterna.seleccionarOrden()` | `mostrarOrdenesPendientes` (con `ordenSeleccionada`) · `mostrarAlertaFacturacion` |
| `POST /fin/comprobantes` | `VistaEmitirFacturaInterna.onEmitirComprobanteClick()` | `ControladorEmitirFacturaInterna.emitirComprobante()` | `mostrarComprobanteEmitido` · `mostrarAlertaFacturacion` |
| `GET /fin/comprobantes/{numeroComprobante}/pdf` | botón «Descargar PDF» | `ControladorEmitirFacturaInterna.generarPdf(comprobante)` | PDF · 404 `mostrarAlertaFacturacion` |

Permisos por rol: `geartrace_api/geartrace/seg/permisos.py`.

Fuera de las pantallas (fase 5):

| Origen | Ruta | Entrada → operación |
|---|---|---|
| Alexa (skill en modo desarrollo) | `POST /alexa` | `InBoundInterpreteVoz.recibirComandoVoz(comando)` → `ControladorLocalizarArticulo.procesarComandoVoz(termino)` → `OutBoundInterpreteVoz.enviarConfirmacionVoz(mensaje)` |
| Planificador de Agentes Tiempo (cada 2 s, en el `lifespan`) | — | `InBoundTemporizadorLed.recibirEventoTiempoCumplido(indice)` → `ControladorApagarIndicadorLed.procesarTiempoCumplido(indiceLed)` |
| API → servicio LED | `POST {LED_URL}/led` | `OutBoundTiraLed.enviarEncendidoLed(indice, color)` / `enviarApagadoLed(indice)` con `SolicitudLed` → `RespuestaLed` |

Servicio LED (`geartrace_led/geartrace_led.py`, puerto 8100): `POST /led` exige la cabecera
`X-Clave-Led` igual a `LED_CLAVE` (si no, 401); índice fuera de 0..4, color o acción inválidos → 400.
`GET /salud` es abierto. Guarda estado y bitácora en `geartrace_led/led_local.db`. Con
`LED_SIMULADO=1` (PC) solo registra; en la Raspberry usa la tira por GPIO 18.

La configuración de la skill, Railway, ngrok y la Raspberry (todo lo que no es código) está en
[`ALEXA.md`](ALEXA.md).

## Arrancar los servicios a mano (alternativa al lanzador)

En tres terminales, con el entorno activado:

```bash
# 1. API (http://localhost:8000/salud)
cd geartrace_api && uvicorn main:app --reload --port 8000

# 2. Front web (http://localhost:3000)
cd geartrace_web && API_URL=http://localhost:8000 uvicorn app:app --reload --port 3000

# 3. Servicio LED simulado (http://127.0.0.1:8100/salud)
cd geartrace_led && LED_SIMULADO=1 uvicorn geartrace_led:app --host 127.0.0.1 --port 8100
```

## Interfaz gráfica (fase 4)

Usuarios de demostración (solo desarrollo): `gerente` / `Gerente#2026`, `mecanico` / `Mecanico#2026`,
`bodeguero` / `Bodeguero#2026`, `contador` / `Contador#2026`, `cliente` / `Cliente#2026`,
`proveedor` / `Proveedor#2026`. Cada rol ve en el menú solo lo que puede usar (REQ-IU-03).

| Pantalla | Dirección | Roles |
|---|---|---|
| Localizar artículo (CU-INV-07) | `http://localhost:3000/inv/localizar-articulo` | Gerente, Mecánico, Bodeguero |
| Registrar orden de trabajo (CU-SER-04) | `http://localhost:3000/ser/registrar-orden-trabajo` | Gerente |
| Crear pedido de reposición (CU-ABA-05) | `http://localhost:3000/aba/crear-pedido-reposicion` | Gerente, Bodeguero |
| Emitir factura interna (CU-FIN-01) | app de escritorio (o `uvicorn` de abajo) | Gerente, Contador |

```bash
# PWA del cliente (desde la raíz del repositorio); en Chrome: menú ⋮ → «Instalar GearTrace»
API_URL=http://localhost:8000 uvicorn geartrace_movil.app:app --port 3001
# App del contador: abre la ventana de pywebview (necesita pip install -r geartrace_escritorio/requirements.txt)
API_URL=http://localhost:8000 python geartrace_escritorio/escritorio.py
# Ejecutable de Windows (en Windows): pyinstaller geartrace_escritorio/geartrace_escritorio.spec --noconfirm
```

Cómo reproducir a mano cada estado de `docs/pantallas.md` (datos de demostración):
- **INV:** «filtro de aceite» (ubicación), «pastillas» (stock bajo), con el servicio LED apagado (LED sin respuesta), «Bujía iridio XZ-900» (no encontrado), vacío (consulta vacía).
- **SER:** `ABC-1234` (datos y mecánicos; km 78 000 → kilometraje menor; sin motivo → datos incompletos), `PBA-5678` (orden creada), `GYE-0457` (no registrado), `GBC-9012` (orden activa), sin mecánicos con `UPDATE ser.mecanico SET disponible = false`.
- **ABA:** proveedor «Frenos y Suspensiones Cuenca S.A.»; cantidad `-2` (no válida); el mismo artículo dos veces (duplicado); «Confirmar» sin líneas (sin artículos).
- **FIN:** `OT-2026-001` (con repuestos), `OT-2026-002` (sin repuestos), escribir `OT-2026-003` (no concluida).

**Vercel** (fase 7): `geartrace_web` → Root Directory `geartrace_web` (FastAPI sin configuración, `app.py`,
`.python-version` 3.13). `geartrace_movil` → Root Directory = raíz del repositorio; `pyproject.toml` indica
`geartrace_movil.app:app` y `.vercelignore` deja fuera la API y la Raspberry. Así la PWA usa las mismas
Vistas de `geartrace_web` sin copiarlas. Variable `API_URL` en ambos proyectos.

## Pruebas

```bash
pytest -q              # todo; las marcadas «postgres» se saltan si no hay DATABASE_URL_PRUEBAS
pytest -q -m postgres  # solo migraciones, trigger de auditoría y secuencias (PostgreSQL real)
pytest -q tests/gui    # GUI con Playwright (antes, una vez: python -m playwright install chromium)
herramientas/pruebas.sh               # TODO: levanta PostgreSQL local, pytest con cobertura, carga RNF-PER-04 (1 min) e informes
herramientas/pruebas.sh --minutos 10  # igual, con la carga completa de RNF-PER-04
```

**Informes para la sustentación** (fase 6, en `informes/`; se regeneran, no se editan a mano):

| Archivo | Qué demuestra | Lo genera |
|---|---|---|
| `nombres.md` | Cada clase del diagrama → archivo, atributos y operaciones encontrados con el nombre exacto | `tests/test_nombres_diagrama.py` |
| `matriz-trazabilidad.md` | Por integrante: CU → flujo (básico/ALT/EX) → RF → pruebas de API y GUI → clases y archivos → RNF | `herramientas/matriz_trazabilidad.py` (y `tests/test_trazabilidad.py`) |
| `rnf.md` | RNF medidos en local con sus números, y los que se verifican en el despliegue | `tests/rnf/`, `herramientas/carga_rnf_per_04.py`, `herramientas/informe_rnf.py` |
| `cobertura.txt` | Cobertura de líneas de la API, el front y el servicio LED | `herramientas/pruebas.sh` |

`tests/test_dependencias.py` vigila la regla 8 de `CLAUDE.md` (Modelo sin Controlador ni Vista, Vistas sin
Modelo, dependencias entre módulos permitidas y sin ciclos).

Las pruebas de `tests/gui/` levantan la API y los tres fronts en hilos (SQLite con datos de
demostración) y guardan una captura por estado en `tests/gui/capturas/`, con el mismo nombre que
el PNG de Penpot en `docs/pantallas/`.

Las pruebas del Modelo usan SQLite en memoria (rápidas). Las marcadas `postgres` **borran y
recrean** la base de `DATABASE_URL_PRUEBAS`: nunca la apuntes a la base de trabajo.

`tests/test_nombres_diagrama.py` verifica que cada clase de `docs/clases.json` exista con el
nombre, los atributos y las operaciones exactos del diagrama. Debe pasar al final de cada fase.

## Esqueleto de clases

`herramientas/generar_esqueleto.py` crea un archivo por clase del diagrama a partir de
`docs/clases.json`. **Nunca sobrescribe** archivos existentes: si el diagrama cambia,
regenera `docs/clases.json` y ejecuta

```bash
python herramientas/generar_esqueleto.py --simular   # ver qué crearía
python herramientas/generar_esqueleto.py
```

Los cambios en clases ya existentes (atributos u operaciones nuevos) se hacen a mano:
`test_nombres_diagrama.py` dice qué falta.

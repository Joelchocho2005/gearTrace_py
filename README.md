# GearTrace

Sistema web de gestión logística para talleres mecánicos, con una maqueta Pick-to-Light
(Raspberry Pi 4 + tira WS2812B). Proyecto de Ingeniería de Software, Universidad de Cuenca.

Contexto y reglas del proyecto: [`CLAUDE.md`](CLAUDE.md). Dudas y desviaciones: [`PENDIENTES.md`](PENDIENTES.md).

## Artefactos

| Carpeta | Qué es | Dónde corre | Puerto local |
|---|---|---|---|
| `geartrace_api/` | API REST (Controladores, Modelo, InBound/OutBound) | Railway | 8000 |
| `geartrace_web/` | Front (FastAPI + Jinja2 + HTMX, clases VistaX) | Vercel | 3000 |
| `geartrace_led/` | Controlador de Tira LED | Raspberry Pi (root) | 8100 |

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

## API REST (fase 3)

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

Por voz (CU-EXT-01) se usa `ControladorLocalizarArticulo.procesarComandoVoz(termino)`; su ruta
`POST /alexa` llega en la fase 5. Permisos por rol: `geartrace_api/geartrace/seg/permisos.py`.

## Arrancar los tres servicios en local

En tres terminales, con el entorno activado:

```bash
# 1. API (http://localhost:8000/salud)
cd geartrace_api && uvicorn main:app --reload --port 8000

# 2. Front web (http://localhost:3000)
cd geartrace_web && API_URL=http://localhost:8000 uvicorn app:app --reload --port 3000

# 3. Servicio LED simulado (http://127.0.0.1:8100/salud)
cd geartrace_led && LED_SIMULADO=1 uvicorn geartrace_led:app --host 127.0.0.1 --port 8100
```

## Pruebas

```bash
pytest -q              # todo; las marcadas «postgres» se saltan si no hay DATABASE_URL_PRUEBAS
pytest -q -m postgres  # solo migraciones, trigger de auditoría y secuencias (PostgreSQL real)
```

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

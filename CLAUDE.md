# GearTrace: contexto para Claude Code

Lee este archivo completo antes de tocar código. Responde y escribe comentarios, mensajes de commit y documentación en **español**.

## 1. Qué es el proyecto

GearTrace es un sistema de gestión logística (web del taller, PWA del cliente y aplicación de escritorio del contador, todos sobre la misma API) para talleres mecánicos, proyecto de Ingeniería de Software (Universidad de Cuenca). Incluye una maqueta Pick-to-Light: una Raspberry Pi 4 con una tira LED WS2812B de 5 posiciones (una por caja) que se enciende al localizar un repuesto, y de forma opcional un comando de voz por Alexa.

Equipo y módulos con responsable:

| Sigla | Módulo (nombre del paquete en el diagrama) | Responsable | Caso de uso que se implementa completo |
|---|---|---|---|
| INV | Gestión de Inventario y Almacén | Joel Chocho | CU-INV-07 Localizar artículo (web y por voz) |
| SER | Gestión de Vehículos y Servicio Técnico | Leonardo Sánchez | CU-SER-04 Registrar orden de trabajo |
| ABA | Gestión de Proveedores y Abastecimiento | Josué Ordóñez | CU-ABA-05 Crear pedido de reposición |
| FIN | Gestión de Facturación y Contabilidad | Diego Añazco | CU-FIN-01 Emitir factura interna |
| CLI | Gestión de Clientes | sin responsable (dependencia) | — |
| SEG | Gestión de Usuarios y Seguridad | sin responsable (dependencia) | inicio y cierre de sesión, validar rol, auditoría |

Roles de usuario (ERS 2.4): Gerente, Mecánico, Bodeguero, Contador, Cliente, Proveedor. "Agente Tiempo" es un actor del sistema (tareas programadas).

## 2. Regla número uno: los nombres son los del diagrama

Es requisito de calificación: **carpetas, archivos, clases, atributos y operaciones deben llamarse EXACTAMENTE igual que en los diagramas**. La fuente de verdad es:

- `docs/clases-por-modulo.md` (legible) y `docs/clases.json` (para scripts): todas las clases de las 6 pestañas MVC/MBC con sus atributos y operaciones, extraídas del draw.io oficial.
- `docs/secuencias.md`: el orden de llamadas de los 4 casos de uso (las flechas son operaciones).

Reglas concretas:

1. Un archivo por clase, con el **mismo nombre que la clase**: `ControladorLocalizarArticulo.py` contiene `class ControladorLocalizarArticulo`. No conviertas a snake_case.
2. Atributos con el nombre exacto, en camelCase, sin guion bajo: `self.txtTerminoBusqueda`, `self.indicadorLED`, `stockMinimo`. No agregues prefijos `_`.
3. Operaciones con el nombre exacto y los parámetros exactos del diagrama: `consultarPorArticulo(self, codigoArticulo)`, `enviarEncendidoLed(self, indice, color)`.
4. Si una operación aparece sin parámetros (`localizarArticulo()`) pero necesita datos del formulario, recibe **un solo** parámetro `datos` (un modelo Pydantic). Anota cada caso en `PENDIENTES.md`.
5. No inventes clases de dominio, atributos ni operaciones. Si falta algo para que el caso de uso funcione, **detente, anótalo en `PENDIENTES.md` y pregunta**. Sí puedes agregar infraestructura que no es del diseño (configuración, sesión de BD, rutas FastAPI, `main.py`, plantillas base, utilidades de pruebas); ponla en `nucleo_comun/` o en archivos `rutas.py` y nunca le pongas nombres que parezcan clases del diagrama.
6. Las relaciones del Modelo (composición, agregación, asociación, herencia) se implementan con claves foráneas y `relationship` de SQLAlchemy. Esas columnas extra se permiten solo si implementan una relación dibujada.
7. Clases de "paquete externo": están dibujadas en el módulo que las usa, pero se implementan **una sola vez** en su módulo dueño y se importan desde ahí.
8. Dependencias permitidas (sin ciclos): Vista o InBound → Controlador; Controlador → OutBound, otro Controlador o Modelo. El Modelo nunca importa Controlador ni Vista. Entre módulos: FIN → SER, CLI, SEG; SER → CLI, INV, SEG; ABA → INV, SEG; CLI → SEG; INV → SEG; SEG → nadie.
9. El **Controlador orquesta**: la Vista solo captura datos y muestra resultados; las reglas de negocio van en el Controlador y en las operaciones del Modelo.

Hay un test que vigila esto: `tests/test_nombres_diagrama.py` (lo crea la fase 1). Debe pasar al final de cada fase.

## 3. Stack confirmado (no cambiarlo)

Despliegue vigente desde el 10-dic-2026 (decisión del grupo, por indicación del ingeniero): la Raspberry Pi queda **solo con lo básico** (servicio LED y túnel); la API va a **Railway** y la base a **Supabase**, ambos en plan gratis.

| Necesidad | Tecnología |
|---|---|
| Lenguaje | Python 3.13 |
| API (backend REST) | FastAPI 0.165 + Uvicorn 0.55 en **Railway** (plan Free, URL HTTPS pública `*.up.railway.app`, escucha en `$PORT`) |
| DataTypes y validación | Pydantic 2.14 |
| Base de datos | **PostgreSQL en Supabase** (plan Free, 500 MB). Un esquema real por módulo (`seg`, `cli`, `inv`, `ser`, `aba`, `fin`). SQLAlchemy 2.1 + Alembic 1.20 + **psycopg 3** (`postgresql+psycopg://`). Conexión por el *Session pooler* de Supabase (IPv4) con `sslmode=require` |
| Clientes (los tres consumen la misma API) | **geartrace_web**: web del taller en Vercel (Vistas INV, SER, ABA, CLI, SEG). **geartrace_movil**: PWA instalable en el celular del cliente, publicada en Vercel (Vistas CLI, SEG). **geartrace_escritorio**: aplicación de escritorio del contador (Vistas FIN, SEG) con pywebview, empaquetada con PyInstaller |
| Front | FastAPI + Jinja2 3.1 + HTMX 2.0 + CSS propio responsive (desde 320 px). Sin base de datos; llama a la API por httpx usando `API_URL` |
| Tiempo real (avance de OT, RNF-PER-03) | Server-Sent Events con HTMX |
| Autenticación | PyJWT 2.15 + bcrypt 5.1; un rol por cuenta; token en cookie httpOnly del front, enviado a la API como `Authorization: Bearer` |
| PDF | WeasyPrint 70 (dentro de la API) |
| Llamadas HTTP | httpx 0.29; hacia el servicio LED con **2 s** de espera máxima |
| Servicio LED (Raspberry Pi) | proceso único en la Raspberry: FastAPI + rpi_ws281x 5.0 en `127.0.0.1:8100`, GPIO 18, corre como root; base propia `led_local.db` (SQLite). La API lo alcanza por el túnel de ngrok y envía la cabecera `X-Clave-Led` (clave compartida `LED_CLAVE`) |
| Voz (opcional) | ASK SDK para Python (`ask-sdk-core` 1.19, `ask-sdk-webservice-support` 1.3); endpoint `POST /alexa` en la API de Railway; skill en modo desarrollo, nunca publicada |
| Exposición de la Raspberry | ngrok agente v3, dominio fijo gratuito, como servicio systemd; el túnel apunta al servicio LED (`8100`). La Raspberry no abre puertos |
| Arranque en la Raspberry | systemd: `geartrace-led.service`, `geartrace-ngrok.service`, `geartrace-ngrok-vigia.timer` |
| Respaldo (RNF-STO-01) | flujo programado de GitHub Actions con `pg_dump` diario de Supabase, artefacto con retención de 7 días |
| Pruebas | pytest 9.2, cliente de pruebas de FastAPI, Playwright 1.65 con `pytest-playwright` |

Librerías externas por artefacto (las que aparecen como «library» en el diagrama de despliegue; FastAPI, Uvicorn y Pydantic no se dibujan):
- geartrace_api: SQLAlchemy, Alembic, PyJWT, bcrypt, WeasyPrint, httpx, ask-sdk-core, ask-sdk-webservice-support (psycopg se instala igual, pero el grupo decidió no dibujarlo).
- geartrace_web: Jinja2, httpx, HTMX. geartrace_movil: HTMX. geartrace_escritorio: pywebview, Jinja2, httpx, PyInstaller.
- geartrace_led.py: rpi_ws281x.

Versiones: son las que fijó el DDS el 6-dic-2026. Si alguna no existe en PyPI, usa la estable más reciente y anótalo en `PENDIENTES.md`.

Prohibido: Docker o contenedores, React u otro framework JS, proxy inverso propio, servidor de correo (las alertas son **solo dentro de la app**), pasarelas de pago o facturación tributaria real, servicios o planes de pago (Railway, Supabase, Vercel y ngrok solo en plan gratis). Todo debe costar cero.

## 4. Arquitectura (vista de componentes y despliegue)

Pestaña «Despliegue hecho en clases» del draw.io (v3). Las conexiones solo llevan etiquetas simples. El diagrama no dibuja ngrok, la tira LED ni el equipo del taller, y el Amazon Echo va directo a la API (conexión «Skill Amazon Alexa Console Developer "GearTrace"»); en el código el túnel de ngrok y la tira siguen existiendo. Cada cliente lista una Vista por caso de uso: web del taller (INV, SER, ABA, CLI de gerente, SEG), móvil del cliente (VistaSolicitarCita, VistaConsultarAvanceServicio, VistaRegistrarCuentaCliente, VistaRegistrarSolicitudReclamo, VistaNotificacionesServicio, inicio/cierre de sesión y perfil) y escritorio del contador (las 8 Vistas FIN e inicio/cierre de sesión y perfil).

```
Equipo del taller (navegador) ──Internet (HTTPS)──> Vercel: geartrace_web (Vistas INV, SER, ABA, CLI, SEG)
Celular del cliente: geartrace_movil (PWA, Vistas CLI, SEG) ─────┐
PC del contador: geartrace_escritorio (pywebview, Vistas FIN, SEG)┤
Vercel (geartrace_web) ──────────────────────────────────────────┤ Internet (HTTPS), API_URL
Amazon Echo ─> Alexa Cloud ──── Internet (HTTPS) → /alexa ───────┤
                                                                 ▼
                         Railway: geartrace_api (6 módulos, Intérprete de Voz, Planificador, Núcleo Común)
                            │ Internet (conexión segura)          │ Internet (HTTPS) + X-Clave-Led
                            ▼                                     ▼
                  Supabase: PostgreSQL               ngrok (dominio fijo) ──túnel seguro──> Raspberry Pi 4
                  esquemas seg, cli, inv,                                              ├─ geartrace-led.service (geartrace_led.py)
                  ser, aba, fin                                                        │    └─ led_local.db ──GPIO──> Tira WS2812B (5 LED)
                                                                                       ├─ geartrace-ngrok.service + geartrace-ngrok-vigia.timer
                                                                                       └─ instalar.sh, iniciar_ngrok.sh, vigilar_ngrok.sh, .env / ngrok.yml
```

Componentes de la API (nombres del diagrama de componentes): uno por módulo (interfaces `IInventario`, `IServicioTecnico`, `IAbastecimiento`, `IFacturacion`, `IClientes`, `ISeguridad`), más `Intérprete de Voz` (`IVoz`, `POST /alexa`), `Planificador de Agentes Tiempo` (`ITemporizador`), `Núcleo Común` (`IPersistencia`, `IBaseDatos`) y, fuera de la API, `Controlador de Tira LED` (`ITiraLed`, `POST /led`; `IGpio`). Interfaces de los clientes: `IPaginasWeb` (web), `IPantallasMovil` (PWA), `IVentanasEscritorio` (escritorio).

### Esquemas de datos (PostgreSQL en Supabase, un esquema real por módulo)

| «schema» | Esquema PostgreSQL | Tablas |
|---|---|---|
| DatosSeguridad | `seg` | usuario, gerente, rol, permiso, sesion, registro_auditoria |
| DatosClientes | `cli` | cliente, cuenta_cliente, notificacion_servicio, solicitud_reclamo |
| DatosInventario | `inv` | articulo, categoria, caja, inventario, ajuste_stock, indicador_led |
| DatosServicioTecnico | `ser` | vehiculo, cita, orden_de_trabajo, diagnostico, actividad_servicio, mecanico |
| DatosAbastecimiento | `aba` | proveedor, pedido_reposicion, linea_pedido, solicitud_reposicion (+ proveedor_articulo, decisión 8) |
| DatosFacturacion | `fin` | comprobante, cargo, pago, transaccion_terminal |
| led_local.db (SQLite, en la Raspberry) | — | estado_led, comando_led, configuracion |

Cada módulo escribe solo en su esquema. En el ORM: `__tablename__ = "articulo"` y `__table_args__ = {"schema": "inv"}`; las FK van calificadas (`inv.caja.codigoCaja`). `seg.registro_auditoria` es de solo inserción: trigger PL/pgSQL `BEFORE UPDATE OR DELETE` que lanza error. Los nombres de tabla no se repiten entre esquemas, así las pruebas rápidas pueden correr en SQLite en memoria con `schema_translate_map` (ver sección 9).

## 5. Estructura de carpetas

```
geartrace/                         (raíz del repositorio)
├── CLAUDE.md
├── PENDIENTES.md                  (dudas y desviaciones; lo mantienes tú)
├── docs/                          (contexto: NO editar salvo que se pida)
│   └── pantallas/                 (PNG exportados de Penpot, uno por estado)
├── geartrace_api/                 «artifact» geartrace_api (Railway)
│   ├── main.py                    app FastAPI, /salud, monta rutas y /alexa
│   ├── .python-version            3.13 (lo lee Railway)
│   ├── alembic.ini, alembic/
│   ├── requirements.txt
│   └── geartrace/
│       ├── nucleo_comun/          Núcleo Común: configuración, motor y sesión SQLAlchemy, Base ORM, JWT
│       ├── inv/
│       │   ├── Vista/             solo las InBoundX y OutBoundX del módulo
│       │   ├── Controlador/       ControladorX.py
│       │   ├── Modelo/            entidades ORM (Articulo.py, Caja.py, ...)
│       │   └── rutas.py           endpoints REST que solo invocan al Controlador
│       ├── ser/  aba/  fin/  cli/  seg/   (misma forma)
│       ├── interprete_voz/        componente Intérprete de Voz (handler ASK que usa inv/Vista/InBoundInterpreteVoz)
│       └── planificador_agentes_tiempo/   tareas asyncio que disparan las InBoundTemporizadorX
├── geartrace_web/                 «artifact» geartrace_web (Vercel, taller) y código común de las Vistas
│   ├── app.py                     crear_app(modulos) + app del taller: inv, ser, aba, cli, seg
│   ├── inv/Vista/VistaLocalizarArticulo.py ...   (clases VistaX: atributos = campos, on...Click = acciones, mostrar... = render)
│   ├── ser/Vista/ ...  aba/Vista/ ...  fin/Vista/ ...  cli/Vista/ ...  seg/Vista/ ...
│   ├── templates/                 base.html, barra lateral, y una plantilla por Vista: templates/inv/VistaLocalizarArticulo.html
│   └── static/css/geartrace.css
├── geartrace_movil/               «artifact» geartrace_movil (PWA del cliente, Vercel): app.py = crear_app(["cli", "seg"]), manifest.webmanifest, sw.js, iconos
├── geartrace_escritorio/          «artifact» geartrace_escritorio (contador): escritorio.py (pywebview + crear_app(["fin", "seg"]) en 127.0.0.1), geartrace_escritorio.spec (PyInstaller)
├── geartrace_led/                 «artifact» geartrace_led.py (Controlador de Tira LED, Raspberry Pi)
│   └── geartrace_led.py
├── raspberry/                     solo lo básico: systemd (led, ngrok, vigía) y scripts (instalar.sh, iniciar_ngrok.sh, vigilar_ngrok.sh, ngrok.yml.ejemplo, .env.ejemplo)
├── herramientas/                  iniciar_bd.sh (Alembic + datos de demostración contra DATABASE_URL)
├── .github/workflows/respaldo.yml respaldo diario con pg_dump (7 días)
└── tests/
```

Notas de nombres: la carpeta de cada módulo usa la sigla (`inv`, `ser`...) porque el nombre del paquete del diagrama tiene espacios y tildes; los subpaquetes se llaman `Vista`, `Controlador` y `Modelo` como en el diagrama. En el diagrama las InBound/OutBound están dentro del subpaquete Vista, por eso viven en `geartrace_api/geartrace/<mod>/Vista/`. Las clases VistaX (pantallas) existen **una sola vez**, en `geartrace_web/<mod>/Vista/`; geartrace_movil y geartrace_escritorio solo montan las de sus módulos con `crear_app(modulos)`.

## 6. Cómo se conecta Vista → Controlador a través de la red

1. El usuario actúa en la pantalla: HTMX llama a una ruta del front que ejecuta `VistaX.onAlgoClick()`.
2. `onAlgoClick()` lee sus atributos (`txt...`, `cmb...`) y llama por httpx a la ruta REST de la API.
3. La ruta (`rutas.py`) solo construye el Controlador y llama a la operación del diagrama (`ControladorX.algo()`).
4. El Controlador orquesta (Modelo, otros Controladores, OutBound) y responde JSON con el campo `"vista"` = nombre de la operación de la Vista que debe ejecutarse (`"mostrarUbicacionExacta"`, `"mostrarMensaje"`, `"mostrarAlertaOrden"`...) y los datos.
5. El front llama a ese método `VistaX.mostrar...()` que renderiza el fragmento HTML.

Así cada flecha "Controlador → Vista" de los diagramas de secuencia existe en el código. En la plantilla HTML, el `id` y el `name` de cada control son el nombre del atributo (`id="txtTerminoBusqueda"`).

## 7. Interfaz gráfica

- Pantallas objetivo: `docs/pantallas.md` (qué elemento corresponde a qué atributo u operación) y los PNG de `docs/pantallas/`. Deben verse como esos diseños (Penpot) y como el prototipo de baja fidelidad de la ERS.
- Estilo: `docs/estilo-visual.md` manda. Paleta básica de 10 colores (fondo #020617, paneles #0F172A, bordes #64748B, botón #C2410C, texto blanco), fuente Inter, sin vidrio, sin degradados, sin neón, sin colores de estado. Barra lateral oscura. `docs/estandar-diseno-visual-v1.2.md` es referencia para tipografía, espaciado, radios, foco y accesibilidad; donde choque con `estilo-visual.md`, gana `estilo-visual.md`.
- Responsive desde 320 px, sin scroll horizontal. El menú oculta opciones que el rol no puede usar (REQ-IU-03).

## 8. Reglas de negocio clave (ERS)

- Localizar artículo: búsqueda vacía → pedir término (EX 2.1); sin coincidencias → "no encontrado", se registra búsqueda fallida, sin LED (EX 3.1); stock ≤ mínimo → aviso "Inventario crítico" (ALT 3.2); LED no responde en 2 s → aviso y la búsqueda continúa (EX 4.1, RNF-DIS-01); se registra en auditoría.
- Orden de trabajo: código `OT-YYYY-NNN` correlativo por año; estado inicial «En Diagnóstico»; estados activos: «En Diagnóstico», «En Proceso», «En Espera de Repuestos»; final «Concluido».
- Pedido de reposición: cantidad entero > 0; artículo repetido suma cantidad; sin líneas no se emite ("Debe ingresar al menos un artículo para poder generar el pedido"); estado inicial «Generado»; error de BD → "Error al guardar el pedido. Intente nuevamente" sin perder datos en pantalla; PDF imprimible en ≤ 3 s.
- Factura interna: solo OT «Concluido» ("La OT debe estar en estado Concluido"); cargo por servicio siempre; cargo por repuesto solo si hubo repuestos; comprobante en «Pendiente de Cobro»; solo Contador y Gerente facturan; el Cliente solo ve sus comprobantes; emisión, pago y anulación quedan en auditoría.
- Facturas: las emite el propio taller. `InBoundFacturacionElectronica` y `OutBoundFacturacionElectronica` existen como clases de diseño, pero **no se conectan a ningún servicio externo** (ver `PENDIENTES.md` inicial).

## 9. Forma de trabajar

- Se trabaja **por fases** (`fases/fase-N-*.md`). Haz solo lo que pide la fase actual. Al terminarla, verifica su criterio de "listo", ejecuta las pruebas, actualiza `PENDIENTES.md` y haz un commit `fase N: ...`.
- Antes de programar una fase, presenta un plan corto y espera aprobación.
- Si los diagramas y la ERS se contradicen, gana el diagrama para los nombres y la ERS para el comportamiento. Si no puedes resolverlo, pregunta.
- No borres ni edites `docs/`. No subas secretos: `.env` va en `.gitignore`; solo se versiona `.env.ejemplo`.
- Comandos habituales: `python -m venv .venv`, `pip install -r geartrace_api/requirements.txt`, `uvicorn main:app --reload --port 8000` (desde `geartrace_api`), `uvicorn app:app --reload --port 3000` (desde `geartrace_web`), `pytest -q`.
- En desarrollo (PC): API en :8000 contra el proyecto de Supabase (`DATABASE_URL`), front en :3000 con `API_URL=http://localhost:8000`, servicio LED con `LED_SIMULADO=1` y `LED_URL=http://127.0.0.1:8100` (registra en consola y en `led_local.db` en vez de usar el GPIO, porque rpi_ws281x solo funciona en la Raspberry).
- Pruebas: las rápidas usan SQLite en memoria con `schema_translate_map={"seg": None, "cli": None, "inv": None, "ser": None, "aba": None, "fin": None}`; las marcadas `@pytest.mark.postgres` (trigger de auditoría, migraciones) corren contra `DATABASE_URL_PRUEBAS`, un segundo proyecto gratis de Supabase, y se saltan si esa variable no existe.

## 10. Documentos de referencia en `docs/`

| Archivo | Contenido |
|---|---|
| `clases-por-modulo.md`, `clases.json` | Catálogo exacto de clases, atributos, operaciones, relaciones y dependencias |
| `secuencias.md` | Diagramas de secuencia de alto nivel de los 4 CU (y la variante por voz) |
| `casos-de-uso.md` | Flujos de la ERS de los 4 CU y de CU-EXT-01 (voz), RNF relevantes |
| `interfaces-y-despliegue.md` | Interfaz con la tira LED (DataTypes), Alexa, componentes, nodos (Railway, Supabase, Vercel, Raspberry), systemd, ngrok |
| `pantallas.md` | Elementos de cada pantalla ↔ atributo u operación de la Vista |
| `estilo-visual.md`, `estandar-diseno-visual-v1.2.md` | Reglas visuales |
| `pendientes-iniciales.md` | Inconsistencias y datos faltantes detectados al armar este paquete, con la decisión por defecto |

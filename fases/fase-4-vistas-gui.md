# Fase 4 · Vistas y GUI

Antes de esta fase: exporta los PNG de Penpot a `docs/pantallas/` (ver la guía).

---

Fase 4 de GearTrace: vistas y GUI. Lee `CLAUDE.md` (secciones 2, 6 y 7), `docs/pantallas.md`, `docs/estilo-visual.md`, las secciones 4 a 11 de `docs/estandar-diseno-visual-v1.2.md` y mira todas las imágenes de `docs/pantallas/`. Muéstrame un plan corto antes de programar.

Objetivo: los tres clientes con las pantallas de los 4 CU iguales a los diseños de Penpot, más inicio y cierre de sesión: `geartrace_web` (taller: INV, SER, ABA, CLI, SEG), `geartrace_movil` (PWA del cliente: CLI, SEG) y `geartrace_escritorio` (contador: FIN, SEG). Las clases VistaX existen una sola vez en `geartrace_web/<mod>/Vista/` (CLAUDE.md sección 5).

Tareas
1. `static/css/geartrace.css` con variables `--gt-...` y solo la paleta de `docs/estilo-visual.md`. Fuentes Inter y JetBrains Mono. Responsive desde 320 px sin scroll horizontal; la barra lateral se vuelve menú desplegable en móvil.
2. `templates/base.html`: barra lateral oscura con navegación por módulo que oculta lo que el rol no puede usar (REQ-IU-03), barra superior con usuario y, en INV, el estado de conexión de la Raspberry (consulta `/salud` del servicio LED a través de la API).
3. `VistaIniciarSesion` y `VistaCerrarSesion` (atributos y operaciones del catálogo). El token va en cookie httpOnly, `Secure` en producción.
4. Para cada CU, la clase Vista ya generada (`VistaLocalizarArticulo`, `VistaRegistrarOrdenTrabajo`, `VistaCrearPedidoReposicion`, `VistaEmitirFacturaInterna`):
   - los atributos `txt...`, `cmb...`, `tabla...`, `lbl...` son los controles de la plantilla, con `id` y `name` iguales al atributo;
   - cada `on...Click()` es la acción HTMX: lee los atributos, llama a la ruta REST de la API con httpx y, según el campo `"vista"` de la respuesta, ejecuta el método `mostrar...()` correspondiente;
   - cada `mostrar...()` renderiza el fragmento de la plantilla `templates/<mod>/VistaX.html`.
5. Reproduce **cada estado** de `docs/pantallas.md` (6 de INV, 8 de SER, 7 de ABA, 5 de FIN) con los textos de la ERS. Botón «Descargar PDF» en FIN y PDF del pedido en ABA.
6. `geartrace_web/app.py` expone `crear_app(modulos)` (monta solo las rutas, plantillas y opciones de menú de esos módulos) y la app del taller con `["inv", "ser", "aba", "cli", "seg"]`. `vercel.json` y lo necesario para que corra en Vercel con Python 3.13 (FastAPI tiene configuración cero en Vercel; verifica la documentación actual).
7. `geartrace_movil/`: `app.py` = `crear_app(["cli", "seg"])`, `manifest.webmanifest`, `sw.js` (solo cachea estáticos; los datos siempre van a la API) e iconos, para instalarla en el celular desde el navegador. Segundo proyecto de Vercel; resuelve cómo comparte el código de `geartrace_web` (por ejemplo, desplegar desde la raíz del repositorio) y explícamelo.
8. `geartrace_escritorio/escritorio.py`: levanta `crear_app(["fin", "seg"])` con Uvicorn en `127.0.0.1` (puerto libre) en un hilo y abre una ventana de pywebview sobre esa dirección; `geartrace_escritorio.spec` de PyInstaller que genere un ejecutable para Windows con plantillas y estáticos incluidos. Agrega `pywebview` y `pyinstaller` a su `requirements.txt`.
9. Pruebas Playwright en `tests/gui/` (API y web levantadas en local con datos de demostración): una por estado de cada pantalla, que además guarde una captura en `tests/gui/capturas/` con el mismo nombre que el PNG de Penpot para compararlas. Una prueba a 320 px de ancho que verifique que no hay scroll horizontal.

No hagas: cambiar nombres de atributos para que encajen con el HTML; es el HTML el que usa los nombres del diagrama. No agregues colores fuera de la paleta.

Listo cuando
- Puedo iniciar sesión con cada rol de demostración y solo veo lo que me corresponde.
- La PWA se instala en el celular (o en Chrome con el emulador móvil) y muestra solo CLI y SEG; el ejecutable de escritorio abre la emisión de factura interna.
- Los 26 estados se pueden reproducir a mano y con Playwright, y las capturas se parecen a los PNG de `docs/pantallas/` (dime cuáles difieren y por qué).
- `pytest -q` pasa.

Al terminar: lista de pantallas con su captura, diferencias visuales pendientes en `PENDIENTES.md`, commit `fase 4: vistas y GUI de los 4 casos de uso`.

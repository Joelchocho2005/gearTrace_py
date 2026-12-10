# Fase 1 · Estructura base y entorno

Pega esto en Claude Code tal cual.

---

Fase 1 de GearTrace: estructura base y entorno. Lee primero `CLAUDE.md` completo, `docs/clases-por-modulo.md`, `docs/interfaces-y-despliegue.md` y `docs/pendientes-iniciales.md`. Antes de crear archivos, muéstrame un plan corto y espera mi aprobación.

Objetivo: dejar el repositorio con la estructura de carpetas de `CLAUDE.md` sección 5, los tres proyectos Python arrancando y **un esqueleto de todas las clases del diagrama** con sus nombres exactos.

Tareas
1. Crea la estructura de carpetas de la sección 5 (con `__init__.py` donde haga falta), `.gitignore` (incluye `.venv`, `.env`, `*.db`, `__pycache__`), `.env.ejemplo` (sin secretos: `API_URL`, `JWT_SECRETO`, `DATABASE_URL`, `DATABASE_URL_PRUEBAS`, `LED_URL=http://127.0.0.1:8100`, `LED_CLAVE`, `LED_TIEMPO_ESPERA_SEG=2`, `LED_SIMULADO=1`, `TARIFA_HORA_MANO_OBRA`, `ALEXA_SKILL_ID`, `NGROK_DOMINIO`) y `PENDIENTES.md` con el contenido de `docs/pendientes-iniciales.md`.
2. `requirements.txt` para `geartrace_api`, `geartrace_web` y `geartrace_led` con las versiones de `CLAUDE.md` sección 3 (el de LED instala rpi_ws281x solo en Linux ARM: usa un marcador de entorno). Un `requirements-dev.txt` en la raíz con pytest, pytest-playwright y httpx.
3. `geartrace_api/main.py` con FastAPI y `GET /salud` → `{"estado": "ok"}`. `geartrace_web/app.py` con FastAPI, Jinja2, `templates/base.html` (estructura con barra lateral, sin estilos finales) y `GET /` que la renderiza. `geartrace_led/geartrace_led.py` con FastAPI y `GET /salud`.
4. Escribe un script `herramientas/generar_esqueleto.py` que lea `docs/clases.json` y cree un archivo por clase con el nombre exacto:
   - VistaX → `geartrace_web/<mod>/Vista/VistaX.py`
   - InBoundX / OutBoundX → `geartrace_api/geartrace/<mod>/Vista/`
   - ControladorX → `geartrace_api/geartrace/<mod>/Controlador/`
   - Entidades → `geartrace_api/geartrace/<mod>/Modelo/`
   - Las clases de paquetes externos NO se generan en el módulo que las usa (ya existen en su dueño).
   Cada clase tiene sus atributos exactos (inicializados en `__init__`, tipados cuando el diagrama da el tipo) y sus operaciones exactas con sus parámetros, que por ahora lanzan `NotImplementedError("Fase N")`. Los atributos de controlador tipo `ControladorX` u `OutBoundX` se reciben por el constructor (inyección) con el nombre exacto del atributo. Docstring de clase: módulo, subpaquete y estereotipo. Ejecuta el script y luego bórralo del flujo (déjalo en `herramientas/` para regenerar si cambia el diagrama, pero sin sobrescribir archivos existentes).
5. `tests/test_nombres_diagrama.py`: para cada clase de `docs/clases.json` (sin las de paquetes externos) verifica que existe el archivo con el nombre exacto en la carpeta correcta, que la clase existe, que tiene cada atributo (en instancia o como columna/atributo de clase) y cada operación con los mismos nombres de parámetros. Debe fallar con un mensaje claro que diga qué falta.
6. Escribe en `README.md` cómo crear el entorno virtual, instalar y arrancar los tres servicios en local.

No hagas: lógica de negocio, ORM, pantallas reales, systemd. No cambies ningún nombre del catálogo.

Listo cuando
- `pytest -q` pasa (incluido `test_nombres_diagrama.py`).
- `uvicorn main:app --port 8000` (API), `uvicorn app:app --port 3000` (web) y `uvicorn geartrace_led:app --port 8100` (LED) arrancan y `/salud` responde.
- `git status` no muestra `.env` ni `.venv`.
- `PENDIENTES.md` existe.

Al terminar: dame un resumen de qué creaste, cuántas clases generó el script por módulo y haz commit `fase 1: estructura base y esqueleto de clases`.

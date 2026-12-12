"""Pruebas de la GUI con Playwright (fase 4).

Levanta en hilos, una sola vez por sesión de pytest:
- la API (geartrace_api/main.py) sobre SQLite en un archivo temporal con los datos de demostración,
  con un doble de la tira LED (DobleTiraLed) y del estado de la Raspberry;
- tres fronts: la web del taller (inv, ser, aba, cli, seg), el del escritorio (fin, seg) y la PWA (cli, seg).

Cada prueba abre su propio contexto del navegador con la sesión del rol ya iniciada.
Las capturas se guardan en tests/gui/capturas/ con el mismo nombre que el PNG de Penpot.
"""
from __future__ import annotations

import socket
import threading
import time
from dataclasses import dataclass
from pathlib import Path

import pytest
from sqlalchemy.orm import Session

from tests.api.conftest import CREDENCIALES, DobleTiraLed

CAPTURAS = Path(__file__).resolve().parent / "capturas"
ESCRITORIO_INV = {"width": 1440, "height": 900}   # marcos de Penpot de CU-INV-07
ESCRITORIO = {"width": 1280, "height": 800}       # marcos de Penpot de SER, ABA y FIN


def _arrancar(app) -> tuple[str, object, threading.Thread]:
    import uvicorn

    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        puerto = s.getsockname()[1]
    servidor = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=puerto, log_level="warning", lifespan="on"))
    hilo = threading.Thread(target=servidor.run, daemon=True)
    hilo.start()
    limite = time.monotonic() + 15
    while not servidor.started:
        assert time.monotonic() < limite, "un servidor de prueba no arrancó"
        time.sleep(0.02)
    return f"http://127.0.0.1:{puerto}", servidor, hilo


@dataclass
class EntornoGui:
    api: str
    web: str          # web del taller
    escritorio: str   # front del contador
    movil: str        # PWA del cliente
    motor: object
    tira: DobleTiraLed

    def sesion_bd(self) -> Session:
        return Session(self.motor, expire_on_commit=False)


@pytest.fixture(scope="package")
def entorno_gui(tmp_path_factory):
    import datos_demo
    from app import MODULOS_TALLER, crear_app
    from geartrace.inv.rutas import crear_tira_led, obtener_estado_led
    from geartrace.nucleo_comun import configuracion
    from geartrace.nucleo_comun.base_datos import crear_motor, obtenerSesion
    from geartrace.nucleo_comun.registro_modelos import metadata
    from geartrace_movil.app import crear_app_movil
    from main import app as api

    parches = pytest.MonkeyPatch()
    parches.setenv("JWT_SECRETO", "secreto-solo-para-pruebas-gui-0123456789abcdef")
    parches.setenv("LED_TIEMPO_ESPERA_SEG", "0.3")
    parches.setenv("TARIFA_HORA_MANO_OBRA", "20.00")
    parches.setenv("PLANIFICADOR_ACTIVO", "0")
    parches.setenv("GEARTRACE_ENTORNO", "desarrollo")

    archivo = tmp_path_factory.mktemp("gui") / "geartrace_gui.db"
    motor = crear_motor(f"sqlite:///{archivo}", connect_args={"check_same_thread": False},
                        execution_options={"schema_translate_map": {e: None for e in configuracion.ESQUEMAS}})
    metadata.create_all(motor)
    with Session(motor) as s:
        datos_demo.cargar(s)

    tira = DobleTiraLed()

    def sesion_de_prueba():
        with Session(motor, expire_on_commit=False) as s:
            yield s

    api.dependency_overrides[obtenerSesion] = sesion_de_prueba
    api.dependency_overrides[crear_tira_led] = lambda: tira
    api.dependency_overrides[obtener_estado_led] = lambda: {"conectado": tira.modo == "ok", "simulado": True}

    servidores = []
    url_api, *resto = _arrancar(api)
    servidores.append(resto)
    parches.setenv("API_URL", url_api)
    urls = []
    for front in (crear_app(MODULOS_TALLER), crear_app(["fin", "seg"], nombre="GearTrace · Contador"),
                  crear_app_movil()):
        url, *resto = _arrancar(front)
        urls.append(url)
        servidores.append(resto)

    CAPTURAS.mkdir(exist_ok=True)
    _estados_sesion.clear()
    yield EntornoGui(url_api, *urls, motor=motor, tira=tira)

    for servidor, hilo in servidores:
        servidor.should_exit = True
        hilo.join(timeout=5)
    api.dependency_overrides.clear()
    parches.undo()
    motor.dispose()


_estados_sesion: dict[tuple[str, str], dict] = {}


def iniciar_sesion(pagina, rol: str) -> None:
    usuario, contrasena = CREDENCIALES[rol]
    pagina.goto("/seg/iniciar-sesion")
    pagina.fill("#txtNombreUsuario", usuario)
    pagina.fill("#txtContrasena", contrasena)
    pagina.click("#onIniciarSesionClick")
    pagina.wait_for_url(lambda url: "/seg/iniciar-sesion" not in url)


@pytest.fixture
def abrir(browser, entorno_gui):
    """abrir(rol, ruta, app="web", viewport=ESCRITORIO) → página con la sesión de ese rol iniciada."""
    contextos = []

    def _abrir(rol: str | None, ruta: str, app: str = "web", viewport: dict | None = None):
        base = getattr(entorno_gui, app)
        clave = (app, rol)
        contexto = browser.new_context(base_url=base, viewport=viewport or ESCRITORIO, locale="es-EC",
                                       storage_state=_estados_sesion.get(clave))
        contextos.append(contexto)
        pagina = contexto.new_page()
        if rol and clave not in _estados_sesion:
            iniciar_sesion(pagina, rol)
            _estados_sesion[clave] = contexto.storage_state()
        pagina.goto(ruta)
        return pagina

    yield _abrir
    for contexto in contextos:
        contexto.close()


def capturar(pagina, nombre: str) -> None:
    """Captura de la ventana con el mismo nombre que el PNG de Penpot (docs/pantallas/)."""
    pagina.wait_for_timeout(150)  # fin de la transición de HTMX
    pagina.screenshot(path=str(CAPTURAS / f"{nombre}.png"))


def sin_scroll_horizontal(pagina) -> bool:
    return pagina.evaluate("document.documentElement.scrollWidth <= document.documentElement.clientWidth")

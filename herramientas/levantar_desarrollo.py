"""Levanta GearTrace completo en desarrollo, en Linux y en Windows (infraestructura).

Pasos:
  1. Entorno: crea .venv con Python 3.13 si falta e instala requirements-dev.txt si faltan paquetes.
  2. .env: lo crea desde .env.ejemplo si no existe y genera JWT_SECRETO y LED_CLAVE si están vacíos.
  3. PostgreSQL local: si DATABASE_URL apunta a 127.0.0.1/localhost y no responde, crea y arranca el
     clúster propio (mismo que herramientas/pg_local.sh: usuario geartrace, puerto de la URL, sin sudo).
  4. Base: alembic upgrade head y datos de demostración (ambos idempotentes).
  5. Servicios: API :8000, front web :3000, PWA del cliente :3001 y servicio LED :8100, con recarga automática.
     - LED: si LED_URL apunta a este equipo (127.0.0.1/localhost) se levanta el simulado; si apunta a la
       Raspberry (p. ej. http://192.168.1.50:8100) no se levanta nada y solo se comprueba que responda.
     - Alexa: si NGROK_DOMINIO tiene valor y ngrok está instalado, abre el túnel https://NGROK_DOMINIO → API.
     Muestra su salida con prefijo [api] [web] [movil] [led] [ngrok]. Ctrl+C los detiene todos.

Uso:  python herramientas/levantar_desarrollo.py [--sin-bd] [--sin-demo] [--sin-navegador] [--instalar]
                                                  [--reiniciar-demo]
(normalmente con ./levantar.sh, levantar.bat o levantar_geartrace.exe).

Solo usa la biblioteca estándar: corre antes de que exista el .venv y se puede empaquetar con
PyInstaller (herramientas/construir_exe.bat).
"""
from __future__ import annotations

import argparse
import glob
import os
import secrets
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request
import webbrowser
from pathlib import Path
from urllib.parse import unquote, urlparse

ES_WINDOWS = os.name == "nt"
USUARIO_BD, CLAVE_BD = "geartrace", "geartrace"
BASES = ("geartrace", "geartrace_pruebas")
SERVICIOS = [  # (nombre, carpeta, módulo:app, puerto, host, variables extra)
    ("api", "geartrace_api", "main:app", 8000, "127.0.0.1", {}),
    ("web", "geartrace_web", "app:app", 3000, "127.0.0.1", {"API_URL": "http://localhost:8000"}),
    ("movil", ".", "geartrace_movil.app:app", 3001, "127.0.0.1", {"API_URL": "http://localhost:8000"}),
    ("led", "geartrace_led", "geartrace_led:app", 8100, "127.0.0.1", {"LED_SIMULADO": "1"}),
]
PAQUETES_MINIMOS = "fastapi, uvicorn, sqlalchemy, alembic, psycopg, jwt, bcrypt, httpx, jinja2, multipart"


# ------------------------------------------------------------------ utilidades
def decir(texto: str) -> None:
    print(f"[geartrace] {texto}", flush=True)


def fallar(texto: str) -> None:
    decir(f"ERROR: {texto}")
    if ES_WINDOWS and getattr(sys, "frozen", False):
        input("Pulse Enter para cerrar...")
    sys.exit(1)


def buscar_raiz() -> Path:
    """Carpeta del repositorio: sube desde el ejecutable/script y desde la carpeta actual."""
    inicios = [Path(sys.executable).resolve().parent] if getattr(sys, "frozen", False) else []
    inicios += [Path(__file__).resolve().parent, Path.cwd()]
    for inicio in inicios:
        for carpeta in (inicio, *inicio.parents):
            if (carpeta / "geartrace_api" / "main.py").is_file() and (carpeta / "requirements-dev.txt").is_file():
                return carpeta
    fallar("No encuentro el repositorio de GearTrace. Ejecute esto desde la carpeta del proyecto.")
    raise SystemExit  # para el analizador


def leer_env(ruta: Path) -> dict[str, str]:
    valores: dict[str, str] = {}
    if ruta.is_file():
        for linea in ruta.read_text(encoding="utf-8").splitlines():
            linea = linea.strip()
            if linea and not linea.startswith("#") and "=" in linea:
                clave, valor = linea.split("=", 1)
                valores[clave.strip()] = valor.strip().strip('"').strip("'")
    return valores


def puerto_abierto(host: str, puerto: int) -> bool:
    try:
        with socket.create_connection((host, puerto), timeout=0.5):
            return True
    except OSError:
        return False


def ejecutar(comando: list[str], **opciones) -> subprocess.CompletedProcess:
    return subprocess.run(comando, **opciones)


# ------------------------------------------------------------------ 1. entorno
def python_del_venv(raiz: Path) -> Path:
    return raiz / ".venv" / ("Scripts/python.exe" if ES_WINDOWS else "bin/python")


def python_313_del_sistema() -> list[str] | None:
    candidatos = [["py", "-3.13"]] if ES_WINDOWS else []
    candidatos += [["python3.13"], ["python3"], ["python"]]
    for candidato in candidatos:
        if shutil.which(candidato[0]) is None:
            continue
        r = ejecutar(candidato + ["-c", "import sys; print(sys.version_info[:2] == (3, 13))"],
                     capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip() == "True":
            return candidato
    return None


def preparar_entorno(raiz: Path, forzar_instalacion: bool) -> Path:
    python = python_del_venv(raiz)
    if not python.is_file():
        base = python_313_del_sistema()
        if base is None:
            fallar("Falta Python 3.13. Instálelo (Windows: python.org, marque «Add to PATH»; "
                   "Linux: paquete python3.13 o `uv venv --python 3.13 .venv`) y vuelva a intentar.")
        decir("Creando el entorno virtual .venv con Python 3.13...")
        if ejecutar(base + ["-m", "venv", str(raiz / ".venv")]).returncode != 0:
            fallar("No se pudo crear .venv.")
        forzar_instalacion = True
    faltan = ejecutar([str(python), "-c", f"import {PAQUETES_MINIMOS}"], capture_output=True).returncode != 0
    if forzar_instalacion or faltan:
        decir("Instalando dependencias (requirements-dev.txt); la primera vez tarda unos minutos...")
        if ejecutar([str(python), "-m", "pip", "install", "-r", str(raiz / "requirements-dev.txt")]).returncode != 0:
            fallar("Falló la instalación de dependencias (revise el mensaje de pip).")
    return python


# ------------------------------------------------------------------ 2. .env
def preparar_env(raiz: Path) -> dict[str, str]:
    env, ejemplo = raiz / ".env", raiz / ".env.ejemplo"
    if not env.is_file():
        shutil.copyfile(ejemplo, env)
        decir("Se creó .env a partir de .env.ejemplo.")
    lineas = env.read_text(encoding="utf-8").splitlines()
    generadas = []
    for clave, largo in (("JWT_SECRETO", 48), ("LED_CLAVE", 24)):
        if any(l.strip() == f"{clave}=" for l in lineas):
            valor = secrets.token_urlsafe(largo)
            lineas = [f"{clave}={valor}" if l.strip() == f"{clave}=" else l for l in lineas]
            generadas.append(clave)
    if generadas:
        env.write_text("\n".join(lineas) + "\n", encoding="utf-8")
        decir(f"Se generó {' y '.join(generadas)} en .env.")
    return leer_env(env)


# ------------------------------------------------------------------ 3. PostgreSQL local
def binarios_postgres() -> Path | None:
    """Carpeta con pg_ctl e initdb: el PATH o, en Windows, la instalación de PostgreSQL más nueva."""
    pg_ctl = shutil.which("pg_ctl")
    if pg_ctl:
        return Path(pg_ctl).parent
    if ES_WINDOWS:
        carpetas = glob.glob(r"C:\Program Files\PostgreSQL\*\bin")
        carpetas.sort(key=lambda c: int(Path(c).parent.name) if Path(c).parent.name.isdigit() else 0)
        for carpeta in reversed(carpetas):
            if (Path(carpeta) / "pg_ctl.exe").is_file():
                return Path(carpeta)
    return None


def carpeta_cluster() -> Path:
    if os.environ.get("PG_LOCAL_DATOS"):
        return Path(os.environ["PG_LOCAL_DATOS"])
    if ES_WINDOWS:
        return Path(os.environ.get("LOCALAPPDATA", Path.home())) / "geartrace-pg"
    return Path.home() / ".local" / "share" / "geartrace-pg"


def preparar_postgres(env: dict[str, str]) -> None:
    url = os.environ.get("DATABASE_URL") or env.get("DATABASE_URL", "")
    if not url:
        fallar("DATABASE_URL está vacía en .env (vea .env.ejemplo).")
    partes = urlparse(url.replace("postgresql+psycopg://", "postgresql://"))
    host, puerto = partes.hostname or "", partes.port or 5432
    if host not in ("127.0.0.1", "localhost"):
        decir(f"Base remota ({host}): no se arranca PostgreSQL local.")
        return
    if puerto_abierto("127.0.0.1", puerto):
        decir(f"PostgreSQL ya responde en 127.0.0.1:{puerto}.")
        return

    binarios = binarios_postgres()
    if binarios is None:
        fallar("No encuentro PostgreSQL (pg_ctl). Instálelo (Windows: instalador de postgresql.org, "
               "no hace falta dejar el servicio activo; Linux: paquete postgresql) y vuelva a intentar.")
    ext = ".exe" if ES_WINDOWS else ""
    pg_ctl, initdb, psql = (str(binarios / f"{b}{ext}") for b in ("pg_ctl", "initdb", "psql"))
    datos = carpeta_cluster()
    if not (datos / "PG_VERSION").is_file():
        decir(f"Creando el clúster de PostgreSQL en {datos} ...")
        datos.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile("w", delete=False, suffix=".txt") as archivo:
            archivo.write(CLAVE_BD + "\n")
        try:
            r = ejecutar([initdb, "-D", str(datos), "-U", USUARIO_BD, f"--pwfile={archivo.name}",
                          "--auth-local=scram-sha-256", "--auth-host=scram-sha-256", "-E", "UTF8",
                          "--no-locale"], capture_output=True, text=True)
        finally:
            os.unlink(archivo.name)
        if r.returncode != 0:
            fallar(f"initdb falló:\n{r.stderr}")

    opciones = f"-p {puerto} -c listen_addresses=127.0.0.1"
    if not ES_WINDOWS:
        opciones += f' -k "{datos}"'
    decir(f"Arrancando PostgreSQL local en 127.0.0.1:{puerto} ...")
    r = ejecutar([pg_ctl, "-D", str(datos), "-l", str(datos / "postgres.log"), "-w", "-o", opciones, "start"],
                 capture_output=True, text=True)
    if r.returncode != 0 or not puerto_abierto("127.0.0.1", puerto):
        fallar(f"No arrancó PostgreSQL (vea {datos / 'postgres.log'}).\n{r.stdout}{r.stderr}\n"
               f"Si el clúster ya corre en otro puerto, ajuste DATABASE_URL en .env.")

    entorno = dict(os.environ, PGPASSWORD=unquote(partes.password or CLAVE_BD))
    usuario = unquote(partes.username or USUARIO_BD)
    for base in BASES:
        existe = ejecutar([psql, "-h", "127.0.0.1", "-p", str(puerto), "-U", usuario, "-d", "postgres", "-tAc",
                           f"SELECT 1 FROM pg_database WHERE datname='{base}'"],
                          capture_output=True, text=True, env=entorno)
        if existe.stdout.strip() != "1":
            ejecutar([psql, "-h", "127.0.0.1", "-p", str(puerto), "-U", usuario, "-d", "postgres", "-c",
                      f"CREATE DATABASE {base}"], capture_output=True, env=entorno)
            decir(f"Base creada: {base}")


# ------------------------------------------------------------------ 4. base de datos
_VACIAR_BASE = """
from sqlalchemy import create_engine, text
from geartrace.nucleo_comun import configuracion as c
with create_engine(c.url_bd()).begin() as k:
    k.execute(text("DROP SCHEMA IF EXISTS " + ", ".join(c.ESQUEMAS) + " CASCADE"))
    k.execute(text("DROP TABLE IF EXISTS public.alembic_version"))
"""


def preparar_base(raiz: Path, python: Path, cargar_demo: bool, reiniciar: bool = False, env=None) -> None:
    api = raiz / "geartrace_api"
    if reiniciar:
        host = urlparse((env or {}).get("DATABASE_URL", "")).hostname or ""
        if host not in ("127.0.0.1", "localhost"):
            fallar(f"--reiniciar-demo solo borra una base local; DATABASE_URL apunta a {host or '(vacía)'}.")
        decir("Borrando la base local para volver a los datos de demostración...")
        if ejecutar([str(python), "-c", _VACIAR_BASE], cwd=api).returncode != 0:
            fallar("No se pudo vaciar la base local.")
    decir("Aplicando migraciones (alembic upgrade head)...")
    if ejecutar([str(python), "-m", "alembic", "upgrade", "head"], cwd=api).returncode != 0:
        fallar("Fallaron las migraciones (¿PostgreSQL arriba y DATABASE_URL correcta?).")
    if cargar_demo:
        decir("Cargando datos de demostración (idempotente)...")
        if ejecutar([str(python), "datos_demo.py"], cwd=api).returncode != 0:
            fallar("Falló la carga de datos de demostración.")


# ------------------------------------------------------------------ 5. servicios
def iniciar_servicio(raiz: Path, python: Path, nombre, carpeta, app, puerto, host, extra) -> subprocess.Popen:
    entorno = dict(os.environ, PYTHONUNBUFFERED="1", PYTHONIOENCODING="utf-8", **extra)
    comando = [str(python), "-m", "uvicorn", app, "--reload", "--host", host, "--port", str(puerto)]
    opciones = ({"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if ES_WINDOWS
                else {"start_new_session": True})
    proceso = subprocess.Popen(comando, cwd=raiz / carpeta, env=entorno, stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace",
                               **opciones)

    def reenviar() -> None:
        for linea in proceso.stdout:
            print(f"[{nombre}] {linea.rstrip()}", flush=True)

    threading.Thread(target=reenviar, daemon=True).start()
    return proceso


def led_es_local(env: dict[str, str]) -> bool:
    host = urlparse(env.get("LED_URL") or "http://127.0.0.1:8100").hostname or ""
    return host in ("127.0.0.1", "localhost")


def comprobar_led_real(env: dict[str, str]) -> None:
    """La tira real está en la Raspberry: no se levanta nada, solo se avisa si no responde."""
    url = (env.get("LED_URL") or "").rstrip("/")
    try:
        with urllib.request.urlopen(f"{url}/salud", timeout=3) as r:
            decir(f"Raspberry Pi: {url} responde ({r.read().decode(errors='replace').strip()}).")
    except OSError as error:
        decir(f"AVISO: la Raspberry Pi no responde en {url} ({error}). Las búsquedas seguirán funcionando "
              "con el aviso «El indicador LED no respondió» hasta que la Raspberry esté encendida y en la red.")


def iniciar_ngrok(env: dict[str, str]) -> subprocess.Popen | None:
    """Túnel HTTPS de dominio fijo hacia la API, para que Alexa llegue a POST /alexa (ver PRUEBA-LOCAL.md)."""
    dominio = (env.get("NGROK_DOMINIO") or "").strip().removeprefix("https://").rstrip("/")
    if not dominio:
        return None
    ejecutable = shutil.which("ngrok")
    if ejecutable is None:
        decir("AVISO: NGROK_DOMINIO tiene valor pero ngrok no está instalado: Alexa no podrá llegar a la API.")
        return None
    opciones = ({"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if ES_WINDOWS
                else {"start_new_session": True})
    proceso = subprocess.Popen([ejecutable, "http", "8000", f"--url=https://{dominio}", "--log=stdout",
                                "--log-level=warn"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                               encoding="utf-8", errors="replace", **opciones)

    def reenviar() -> None:
        for linea in proceso.stdout:
            print(f"[ngrok] {linea.rstrip()}", flush=True)

    threading.Thread(target=reenviar, daemon=True).start()
    return proceso


def detener(procesos: list[subprocess.Popen]) -> None:
    for proceso in procesos:
        if proceso.poll() is not None:
            continue
        try:
            if ES_WINDOWS:  # mata el árbol (uvicorn --reload crea un proceso hijo)
                subprocess.run(["taskkill", "/PID", str(proceso.pid), "/T", "/F"], capture_output=True)
            else:
                os.killpg(proceso.pid, signal.SIGTERM)
        except (ProcessLookupError, PermissionError, OSError):
            pass
    for proceso in procesos:
        try:
            proceso.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proceso.kill()


def esperar_salud(puerto: int, segundos: float = 40) -> bool:
    limite = time.monotonic() + segundos
    while time.monotonic() < limite:
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{puerto}/salud", timeout=1) as r:
                if r.status == 200:
                    return True
        except OSError:
            time.sleep(0.4)
    return False


def _interrumpir(_senal, _marco) -> None:
    raise KeyboardInterrupt


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    # Ctrl+C siempre detiene (aunque se herede ignorado); cerrar la terminal o detener la tarea
    # de VS Code (SIGTERM/SIGHUP) también apaga los servicios en orden.
    signal.signal(signal.SIGINT, signal.default_int_handler)
    for nombre in ("SIGTERM", "SIGHUP", "SIGBREAK"):
        if hasattr(signal, nombre):
            signal.signal(getattr(signal, nombre), _interrumpir)
    parser = argparse.ArgumentParser(description="Levanta GearTrace en desarrollo (API, web y LED simulado).")
    parser.add_argument("--sin-bd", action="store_true", help="no arranca PostgreSQL ni aplica migraciones")
    parser.add_argument("--sin-demo", action="store_true", help="no carga los datos de demostración")
    parser.add_argument("--sin-navegador", action="store_true", help="no abre el navegador al terminar")
    parser.add_argument("--instalar", action="store_true", help="reinstala requirements-dev.txt")
    parser.add_argument("--reiniciar-demo", action="store_true",
                        help="borra la base LOCAL y la vuelve a crear con los datos de demostración")
    args = parser.parse_args()

    raiz = buscar_raiz()
    decir(f"Proyecto: {raiz}")
    python = preparar_entorno(raiz, args.instalar)
    env = preparar_env(raiz)
    if not args.sin_bd:
        preparar_postgres(env)
        preparar_base(raiz, python, cargar_demo=not args.sin_demo or args.reiniciar_demo,
                      reiniciar=args.reiniciar_demo, env=env)

    led_local = led_es_local(env)
    servicios = [s for s in SERVICIOS if s[0] != "led" or led_local]
    ocupados = [f"{n} (:{p})" for n, _, _, p, h, _ in servicios if puerto_abierto(h, p)]
    if ocupados:
        fallar(f"Puertos ocupados: {', '.join(ocupados)}. Cierre esos programas y vuelva a intentar.")
    if not led_local:
        comprobar_led_real(env)

    procesos = [iniciar_servicio(raiz, python, *servicio) for servicio in servicios]
    nombres = [s[0] for s in servicios]
    ngrok = iniciar_ngrok(env)
    if ngrok:
        procesos.append(ngrok)
        nombres.append("ngrok")
    try:
        listos = {nombre: esperar_salud(puerto) for nombre, _, _, puerto, _, _ in servicios}
        if not all(listos.values()):
            caidos = [n for n, ok in listos.items() if not ok]
            raise RuntimeError(f"No respondieron: {', '.join(caidos)} (vea los mensajes de arriba).")
        print(flush=True)
        decir("Todo listo:")
        decir("  Front web     http://localhost:3000")
        decir("  PWA cliente   http://localhost:3001")
        decir("  API (docs)    http://localhost:8000/docs")
        if led_local:
            decir("  LED simulado  http://127.0.0.1:8100/salud")
        else:
            decir(f"  LED real      {env.get('LED_URL')} (Raspberry Pi)")
        if ngrok:
            decir(f"  Alexa         https://{env['NGROK_DOMINIO'].removeprefix('https://').rstrip('/')}/alexa "
                  "(endpoint de la skill)")
        decir("  Usuarios demo: gerente / Gerente#2026, mecanico / Mecanico#2026, bodeguero / Bodeguero#2026,")
        decir("                 contador / Contador#2026, cliente / Cliente#2026 (uno por rol; ver README)")
        decir("  App del contador: python geartrace_escritorio/escritorio.py (abre FIN en una ventana)")
        decir("Ctrl+C para detener todo.")
        if not args.sin_navegador:
            webbrowser.open("http://localhost:3000")
        while all(p.poll() is None for p in procesos):
            time.sleep(0.5)
        caido = next(n for n, p in zip(nombres, procesos) if p.poll() is not None)
        raise RuntimeError(f"El servicio «{caido}» se detuvo.")
    except KeyboardInterrupt:
        print(flush=True)
        decir("Deteniendo...")
    except RuntimeError as error:
        decir(f"ERROR: {error}")
    finally:
        detener(procesos)
        decir("Servicios detenidos. PostgreSQL local sigue activo (herramientas/pg_local.sh detener).")


if __name__ == "__main__":
    main()

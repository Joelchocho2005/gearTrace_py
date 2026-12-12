# -*- mode: python ; coding: utf-8 -*-
# PyInstaller: ejecutable de Windows de la aplicación del contador (un solo .exe, sin consola).
# Construir en Windows, desde la raíz del repositorio:
#     pip install -r geartrace_escritorio/requirements.txt
#     pyinstaller geartrace_escritorio/geartrace_escritorio.spec --noconfirm
# Resultado: dist/geartrace_escritorio.exe. Junto a él puede ir geartrace_escritorio.env con API_URL=...
from pathlib import Path

from PyInstaller.utils.hooks import collect_submodules

ESCRITORIO = Path(SPECPATH)
WEB = ESCRITORIO.parent / "geartrace_web"

# Código del front que se carga por nombre (crear_app importa "<modulo>.rutas"; app.py arma además la
# app del taller al importarse, por eso van los seis módulos)
ocultos = [f"{m}.rutas" for m in ("inv", "ser", "aba", "fin", "cli", "seg")]
ocultos += ["nucleo_web.rutas_comunes", "multipart", "python_multipart"]
ocultos += collect_submodules("uvicorn") + collect_submodules("webview")

a = Analysis(
    [str(ESCRITORIO / "escritorio.py")],
    pathex=[str(WEB)],
    datas=[(str(WEB / "templates"), "templates"), (str(WEB / "static"), "static")],
    hiddenimports=ocultos,
    excludes=["sqlalchemy", "weasyprint", "alembic", "psycopg", "tkinter"],
    noarchive=False,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz, a.scripts, a.binaries, a.datas, [],
    name="geartrace_escritorio",
    console=False,
    upx=False,
)

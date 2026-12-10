"""Las rutas solo arman el Controlador e invocan la operación: no importan el Modelo ni deciden reglas."""
import ast
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2] / "geartrace_api" / "geartrace"
RUTAS = sorted(RAIZ.glob("*/rutas.py"))


@pytest.mark.parametrize("ruta", RUTAS, ids=lambda r: r.parent.name)
def test_rutas_no_importan_el_modelo(ruta):
    arbol = ast.parse(ruta.read_text(encoding="utf-8"))
    modulos = [n.module for n in ast.walk(arbol) if isinstance(n, ast.ImportFrom) and n.module]
    assert not [m for m in modulos if ".Modelo." in m], f"{ruta} importa el Modelo"


@pytest.mark.parametrize("ruta", RUTAS, ids=lambda r: r.parent.name)
def test_rutas_sin_consultas_ni_commits(ruta):
    texto = ruta.read_text(encoding="utf-8")
    for prohibido in ("select(", "sesion.", "Session("):  # la sesión solo se pasa al Controlador
        assert prohibido not in texto, f"{ruta} contiene {prohibido}"

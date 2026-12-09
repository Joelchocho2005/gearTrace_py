"""Vigila la regla número uno de CLAUDE.md: los nombres son los del diagrama.

Para cada clase de docs/clases.json (sin las de paquetes externos) comprueba:
  1. que existe el archivo con el nombre exacto en la carpeta correcta;
  2. que el archivo define la clase con ese nombre;
  3. que tiene cada atributo del diagrama (en la instancia, como atributo o
     columna de clase, o asignado como self.<atributo> en el código de la clase);
  4. que tiene cada operación con los mismos nombres de parámetros, en el mismo orden.
     Solo se aceptan, después de los del diagrama, los parámetros extra
     `datos` (regla 4 de CLAUDE.md) y `sesion` (fase 2), anotados en PENDIENTES.md.
Además verifica que las clases de paquetes externos no estén duplicadas en el
módulo que las usa.
"""
from __future__ import annotations

import importlib
import inspect
import json
import re
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
CATALOGO = json.loads((RAIZ / "docs" / "clases.json").read_text(encoding="utf-8"))
PARAMETROS_EXTRA_PERMITIDOS = {"datos", "sesion"}


def ubicacion(sigla: str, clase: dict) -> tuple[Path, str]:
    """(archivo esperado, módulo Python a importar) según CLAUDE.md sección 5."""
    nombre, sub = clase["clase"], clase["subpaquete"]
    if sub == "Vista" and nombre.startswith("Vista"):
        return (RAIZ / "geartrace_web" / sigla / "Vista" / f"{nombre}.py",
                f"{sigla}.Vista.{nombre}")
    return (RAIZ / "geartrace_api" / "geartrace" / sigla / sub / f"{nombre}.py",
            f"geartrace.{sigla}.{sub}.{nombre}")


def nombre_atributo(texto: str) -> str:
    return texto.split(":", 1)[0].strip()


def operacion(texto: str) -> tuple[str, list[str]]:
    m = re.match(r"^(\w+)\((.*)\)$", texto.strip())
    assert m, f"Operación con formato desconocido en el catálogo: {texto!r}"
    return m.group(1), [p.strip() for p in m.group(2).split(",") if p.strip()]


CASOS = [
    pytest.param(sigla, clase, id=f"{sigla}.{clase['subpaquete']}.{clase['clase']}")
    for sigla, modulo in CATALOGO.items()
    for clase in modulo["clases"]
]


def tiene_atributo(cls, instancia, fuente: str, attr: str) -> bool:
    if instancia is not None and hasattr(instancia, attr):
        return True
    if hasattr(cls, attr) or attr in getattr(cls, "__annotations__", {}):
        return True
    return re.search(rf"self\.{re.escape(attr)}\s*[:=]", fuente) is not None


@pytest.mark.parametrize("sigla,clase", CASOS)
def test_clase_igual_al_diagrama(sigla: str, clase: dict) -> None:
    nombre = clase["clase"]
    archivo, modulo_py = ubicacion(sigla, clase)
    rel = archivo.relative_to(RAIZ)

    assert archivo.is_file(), f"Falta el archivo {rel} para la clase {nombre}"

    modulo = importlib.import_module(modulo_py)
    cls = getattr(modulo, nombre, None)
    assert inspect.isclass(cls), f"{rel} no define la clase {nombre} (nombre exacto)"

    faltas: list[str] = []

    try:
        instancia = cls()
    except Exception:  # p. ej. ORM o constructor con argumentos obligatorios
        instancia = None
    try:
        fuente = inspect.getsource(cls)
    except (OSError, TypeError):
        fuente = ""

    for texto in clase["atributos"]:
        attr = nombre_atributo(texto)
        if not tiene_atributo(cls, instancia, fuente, attr):
            faltas.append(f"falta el atributo «{attr}»")

    for texto in clase["operaciones"]:
        op, esperados = operacion(texto)
        metodo = getattr(cls, op, None)
        if not callable(metodo):
            faltas.append(f"falta la operación «{texto}»")
            continue
        reales = [p for p in inspect.signature(metodo).parameters if p not in ("self", "cls")]
        inicio, extra = reales[: len(esperados)], reales[len(esperados):]
        if inicio != esperados or not set(extra) <= PARAMETROS_EXTRA_PERMITIDOS:
            faltas.append(
                f"la operación «{op}» tiene parámetros {reales}; el diagrama dice {esperados}"
                f" (extras permitidos al final: {sorted(PARAMETROS_EXTRA_PERMITIDOS)})"
            )

    assert not faltas, f"{nombre} ({rel}) no coincide con el diagrama:\n  - " + "\n  - ".join(faltas)


DUENOS = {c["clase"]: s for s, m in CATALOGO.items() for c in m["clases"]}
CASOS_EXTERNOS = [
    pytest.param(sigla, ext, id=f"{sigla}.externo.{ext['clase']}")
    for sigla, modulo in CATALOGO.items()
    for ext in modulo["externos"]
    if DUENOS.get(ext["clase"]) != sigla
]


@pytest.mark.parametrize("sigla,externo", CASOS_EXTERNOS)
def test_externo_no_duplicado(sigla: str, externo: dict) -> None:
    nombre = externo["clase"]
    assert nombre in DUENOS, f"{nombre} (externo en {sigla}) no tiene módulo dueño en el catálogo"
    archivo, _ = ubicacion(sigla, externo)
    assert not archivo.exists(), (
        f"{archivo.relative_to(RAIZ)} duplica {nombre}: se implementa una sola vez en "
        f"su módulo dueño ({DUENOS[nombre]}) y se importa desde ahí"
    )

"""Regla 8 de CLAUDE.md: dependencias permitidas, sin ciclos (fase 6).

Se leen los `import` de cada archivo con `ast` (sin ejecutarlo), incluidos los que están dentro de funciones.
- Dentro de un módulo: el Modelo no importa Controlador ni Vista; el Controlador solo usa de Vista las OutBound;
  las Vistas de pantalla (geartrace_web) no importan el Modelo ni el Controlador: hablan con la API.
- Entre módulos: FIN → SER, CLI, SEG; SER → CLI, INV, SEG; ABA → INV, SEG; CLI → SEG; INV → SEG; SEG → nadie.
"""
from __future__ import annotations

import ast
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]
API = RAIZ / "geartrace_api" / "geartrace"
WEB = RAIZ / "geartrace_web"
MODULOS = ("inv", "ser", "aba", "fin", "cli", "seg")
PERMITIDAS = {
    "fin": {"ser", "cli", "seg"},
    "ser": {"cli", "inv", "seg"},
    "aba": {"inv", "seg"},
    "cli": {"seg"},
    "inv": {"seg"},
    "seg": set(),
}


def importaciones(archivo: Path, paquete: str) -> list[str]:
    """Módulos que importa el archivo, con los relativos resueltos contra `paquete`."""
    arbol = ast.parse(archivo.read_text(encoding="utf-8"))
    nombres: list[str] = []
    for nodo in ast.walk(arbol):
        if isinstance(nodo, ast.Import):
            nombres += [a.name for a in nodo.names]
        elif isinstance(nodo, ast.ImportFrom):
            base = nodo.module or ""
            if nodo.level:
                partes = paquete.split(".")[: len(paquete.split(".")) - nodo.level + 1]
                base = ".".join([*partes, base] if base else partes)
            nombres += [f"{base}.{a.name}" for a in nodo.names]
    return nombres


def archivos_api():
    for modulo in MODULOS:
        for archivo in sorted((API / modulo).rglob("*.py")):
            rel = archivo.relative_to(API.parent)
            yield pytest.param(modulo, archivo, id=str(rel))


def archivos_web():
    for modulo in MODULOS:
        for archivo in sorted((WEB / modulo).rglob("*.py")):
            yield pytest.param(modulo, archivo, id=str(archivo.relative_to(WEB)))


def _paquete(archivo: Path, raiz: Path) -> str:
    return ".".join(archivo.relative_to(raiz).with_suffix("").parts[:-1])


def _destino(nombre: str) -> tuple[str | None, str | None, str]:
    """('inv', 'Modelo', 'Articulo') para geartrace.inv.Modelo.Articulo[.Articulo]."""
    partes = nombre.split(".")
    if len(partes) >= 2 and partes[0] == "geartrace" and partes[1] in MODULOS:
        sub = partes[2] if len(partes) > 2 else None
        clase = partes[3] if len(partes) > 3 else ""
        return partes[1], sub, clase
    return None, None, ""


@pytest.mark.parametrize("modulo,archivo", list(archivos_api()))
def test_dependencias_de_la_api(modulo: str, archivo: Path) -> None:
    sub = archivo.parent.name if archivo.parent.name in ("Modelo", "Controlador", "Vista") else None
    faltas = []
    for nombre in importaciones(archivo, _paquete(archivo, API.parent)):
        destino, sub_destino, clase = _destino(nombre)
        if destino is None:
            continue
        if destino != modulo and destino not in PERMITIDAS[modulo]:
            faltas.append(f"{modulo.upper()} → {destino.upper()} ({nombre}) no está permitido")
        if sub == "Modelo" and sub_destino in ("Controlador", "Vista"):
            faltas.append(f"el Modelo importa {sub_destino}: {nombre}")
        if sub == "Controlador" and sub_destino == "Vista" and not clase.startswith(("OutBound", "SolicitudLed", "RespuestaLed")):
            faltas.append(f"el Controlador solo puede usar OutBound (y sus DataTypes) de Vista: {nombre}")
    assert not faltas, "\n".join(faltas)


@pytest.mark.parametrize("modulo,archivo", list(archivos_web()))
def test_las_vistas_no_tocan_modelo_ni_controlador(modulo: str, archivo: Path) -> None:
    faltas = []
    for nombre in importaciones(archivo, _paquete(archivo, WEB)):
        partes = nombre.split(".")
        if partes[0] in ("geartrace", "sqlalchemy") or "Modelo" in partes or "Controlador" in partes:
            faltas.append(nombre)
        elif partes[0] in MODULOS and partes[0] != modulo and partes[0] not in PERMITIDAS[modulo]:
            faltas.append(f"{modulo.upper()} → {partes[0].upper()} ({nombre})")
    assert not faltas, f"{archivo.relative_to(RAIZ)} importa {faltas}"


def test_grafo_entre_modulos_sin_ciclos() -> None:
    """El grafo real (lo que importa la API) es acíclico."""
    grafo: dict[str, set[str]] = {m: set() for m in MODULOS}
    for param in archivos_api():
        modulo, archivo = param.values
        for nombre in importaciones(archivo, _paquete(archivo, API.parent)):
            destino, _, _ = _destino(nombre)
            if destino and destino != modulo:
                grafo[modulo].add(destino)
    visitando, hecho = set(), set()

    def visitar(nodo, camino):
        assert nodo not in visitando, f"ciclo: {' → '.join([*camino, nodo])}"
        if nodo in hecho:
            return
        visitando.add(nodo)
        for siguiente in grafo[nodo]:
            visitar(siguiente, [*camino, nodo])
        visitando.discard(nodo)
        hecho.add(nodo)

    for modulo in MODULOS:
        visitar(modulo, [])
    for modulo, destinos in grafo.items():
        assert destinos <= PERMITIDAS[modulo], f"{modulo}: {destinos - PERMITIDAS[modulo]}"

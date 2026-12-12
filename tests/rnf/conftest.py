"""RNF medibles en local (fase 6). Cada prueba deja su resultado en informes/datos/<RNF>.json y, al
terminar el paquete, herramientas/informe_rnf.py arma informes/rnf.md."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

from tests.api.conftest import (DobleTiraLed, cliente, como, iniciar, sesion_bd,  # noqa: F401 (fixtures)
                                tira)

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "informes" / "datos"


@pytest.fixture
def registrar_rnf(request):
    """registrar_rnf("RNF-PER-01", titulo=..., criterio=..., metodo=..., resultado=..., cumple=..., tabla=[...])"""
    def registrar(rnf: str, **campos) -> None:
        DATOS.mkdir(parents=True, exist_ok=True)
        campos = {"rnf": rnf, "prueba": request.node.nodeid, **campos}
        (DATOS / f"{rnf}.json").write_text(json.dumps(campos, indent=2, ensure_ascii=False, default=str),
                                           encoding="utf-8")
    return registrar


@pytest.fixture(scope="package", autouse=True)
def informe_rnf():
    yield
    sys.path.insert(0, str(RAIZ / "herramientas"))
    try:
        import informe_rnf as generador
        generador.generar()
    finally:
        sys.path.pop(0)

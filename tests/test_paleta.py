"""docs/estilo-visual.md: solo los 10 colores de la paleta, sin degradados ni translúcidos (fase 4)."""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
PALETA = {"#020617", "#0F172A", "#64748B", "#94A3B8", "#CBD5E1", "#E2E8F0", "#FFFFFF", "#F97316", "#C2410C", "#9A3412"}
ARCHIVOS = [RAIZ / "geartrace_web/static/css/geartrace.css", *sorted((RAIZ / "geartrace_web/templates").rglob("*.html")),
            RAIZ / "geartrace_movil/manifest.webmanifest"]


def test_solo_colores_de_la_paleta():
    for archivo in ARCHIVOS:
        texto = archivo.read_text(encoding="utf-8").replace("%23", "#")
        colores = {c.upper() for c in re.findall(r"#[0-9A-Fa-f]{6}\b|#[0-9A-Fa-f]{3}\b", texto)}
        assert colores <= PALETA, f"{archivo.name}: colores fuera de la paleta {colores - PALETA}"
        assert not re.search(r"gradient\(|rgba?\(|hsla?\(|backdrop-filter|opacity:\s*0?\.", texto), \
            f"{archivo.name}: degradados, translúcidos o vidrio"

"""Arma informes/rnf.md con los resultados que dejan las pruebas en informes/datos/*.json (fase 6).

Las pruebas de tests/rnf/ escriben un JSON por RNF; herramientas/carga_rnf_per_04.py escribe
RNF-PER-04.json. Este script solo da formato: no mide nada. Se ejecuta solo al final de
tests/rnf/ y desde herramientas/pruebas.sh.

    python herramientas/informe_rnf.py
"""
from __future__ import annotations

import json
import platform
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
DATOS = RAIZ / "informes" / "datos"
INFORME = RAIZ / "informes" / "rnf.md"

ORDEN = ["RNF-PER-01", "RNF-PER-01-produccion", "RNF-DIS-01", "RNF-PER-04", "RNF-PER-04-humo", "RNF-COM-01", "RNF-SEC-02", "RNF-SEC-03",
         "RNF-USA-01"]

# RNF que no se pueden medir en el PC: dónde y cómo se verifican
FUERA_DE_LOCAL = [
    ("RNF-PER-02", "Respuesta de voz en ≤ 3 s",
     "Necesita el Echo real y la skill en Alexa Cloud (llega a `/alexa` en Railway). En local se prueba la lógica de "
     "`/alexa` con JSON de ejemplo (`tests/api/test_cu_ext_01_alexa.py`); el tiempo hablado se mide con el Echo."),
    ("RNF-PER-03", "Cambio de estado de OT visible en < 1,5 s (SSE)",
     "Las pantallas de avance de OT (CU-SER y CU-CLI de seguimiento) no están entre los 4 CU implementados."),
    ("RNF-DIS-02", "Registrar/consultar OT disponible 99,5 % del horario laboral",
     "API en Railway y base en Supabase (DESPLIEGUE.md): se verifica con el chequeo `/salud` del despliegue; "
     "no se mide en local."),
    ("RNF-STO-01", "Copia diaria guardada 7 días; recuperación ≤ 1 h",
     "`.github/workflows/respaldo.yml`: `pg_dump` diario de Supabase en GitHub Actions, artefacto de 7 días; "
     "la restauración con `pg_restore` se prueba en el despliegue (DESPLIEGUE.md)."),
    ("RNF-SEC-01", "Datos financieros cifrados en tránsito (HTTPS)",
     "Todo el tráfico va por HTTPS: navegador → Vercel → Railway, Railway → Supabase (sslmode=require), "
     "Railway → Raspberry (túnel de ngrok con X-Clave-Led) y Alexa → Railway. Se verifica en el despliegue."),
]


def _seg(valor) -> str:
    if valor is None:
        return "—"
    return f"{valor * 1000:.0f} ms" if valor < 1 else f"{valor:.2f} s".replace(".", ",")


def _estado(cumple) -> str:
    return {True: "✅ cumple", False: "❌ no cumple", None: "⏳ pendiente",
            "parcial": "🟡 cumple en lo implementado"}[cumple]


def _per_04(datos: dict, titulo: str) -> list[str]:
    nombres = {"consulta_catalogo": "Consulta de catálogo de proveedor", "localizar_articulo": "Localizar artículo",
               "emitir_pedido": "Emitir pedido de reposición"}
    lineas = [f"### {titulo}", "",
              f"{datos['usuarios']} usuarios simultáneos durante {datos['segundos'] / 60:g} min "
              f"({datos['fecha']}). Criterio: percentil 95 por debajo del umbral y sin errores.", "",
              "| Operación | Peticiones | Errores | Mediana | p95 | Máximo | Umbral | Resultado |",
              "|---|---|---|---|---|---|---|---|"]
    for tipo, t in datos["tipos"].items():
        lineas.append(f"| {nombres.get(tipo, tipo)} | {t['peticiones']} | {t['errores']} | {_seg(t['mediana_s'])} | "
                      f"{_seg(t['p95_s'])} | {_seg(t['max_s'])} | < {_seg(t['umbral_s'])} | {_estado(t['cumple'])} |")
    return lineas + [""]


def generar() -> Path:
    resultados = {}
    for archivo in sorted(DATOS.glob("*.json")) if DATOS.is_dir() else []:
        resultados[archivo.stem] = json.loads(archivo.read_text(encoding="utf-8"))

    lineas = [
        "# Requisitos no funcionales medidos en local",
        "",
        f"Generado por `herramientas/informe_rnf.py` el {datetime.now():%d/%m/%Y %H:%M} a partir de "
        "`informes/datos/*.json` (no editar a mano).",
        f"Equipo: {platform.system()} {platform.release()}, Python {platform.python_version()}. "
        "API y servicio LED simulado en el mismo PC. La latencia real (Railway → ngrok → Raspberry) la mide "
        "`herramientas/medir_produccion.py` y aparece como «RNF-PER-01 (producción)» cuando ya se corrió.",
        "",
        "## Resumen",
        "",
        "| RNF | Criterio | Resultado medido | Estado |",
        "|---|---|---|---|",
    ]
    for clave in ORDEN:
        r = resultados.get(clave)
        if r is None:
            continue
        if clave.startswith("RNF-PER-04"):
            tipos = r["tipos"]
            resumen = "; ".join(f"{k.replace('_', ' ')} p95 {_seg(v['p95_s'])}" for k, v in tipos.items())
            if clave.endswith("humo"):
                sin_errores = all(v["errores"] == 0 for v in tipos.values())
                lineas.append(f"| RNF-PER-04 (humo en pytest) | 20 usuarios sin errores ({r['segundos']:g} s, carga y API en el "
                              f"mismo proceso: los tiempos no valen como medición) | {resumen} | "
                              f"{'ℹ️ 0 errores' if sin_errores else '❌ con errores'} |")
            else:
                lineas.append(f"| RNF-PER-04 | 20 usuarios: catálogo < 0,5 s, emisiones < 1 s "
                              f"({r['segundos'] / 60:g} min) | {resumen} | {_estado(r['cumple'])} |")
        else:
            lineas.append(f"| {r['rnf']} | {r['criterio']} | {r['resultado']} | {_estado(r['cumple'])} |")
    for rnf, criterio, _ in FUERA_DE_LOCAL:
        lineas.append(f"| {rnf} | {criterio} | no medible con las pruebas | ↗ ver abajo |")
    if "RNF-PER-04" not in resultados:
        lineas += ["", "> RNF-PER-04 de 1 minuto o más todavía no se corrió: `herramientas/pruebas.sh` la ejecuta, o a mano "
                       "con `python herramientas/carga_rnf_per_04.py --minutos 10`."]
    lineas += ["", "## Detalle", ""]
    for clave in ORDEN:
        r = resultados.get(clave)
        if r is None:
            continue
        if clave == "RNF-PER-04":
            lineas += _per_04(r, "RNF-PER-04 · carga con 20 usuarios (herramientas/carga_rnf_per_04.py)")
            continue
        if clave == "RNF-PER-04-humo":
            lineas += _per_04(r, "RNF-PER-04 · prueba de humo dentro de pytest (SQLite)")
            lineas.insert(-1, "> Solo comprueba que 20 usuarios simultáneos no producen errores. El generador de carga y la API "
                              "comparten el proceso (y el GIL de Python) y la base es SQLite, así que sus tiempos no cuentan "
                              "para el criterio; el valor válido es el de la tabla anterior (procesos aparte y PostgreSQL).")
            lineas.insert(-1, "")
            continue
        lineas += [f"### {r['rnf']} · {r['titulo']}", "", f"- **Criterio:** {r['criterio']}",
                   f"- **Cómo se midió:** {r['metodo']}", f"- **Resultado:** {r['resultado']} → {_estado(r['cumple'])}",
                   f"- **Prueba:** `{r['prueba']}`"]
        if r.get("tabla"):
            cabecera = list(r["tabla"][0].keys())
            lineas += ["", "| " + " | ".join(cabecera) + " |", "|" + "---|" * len(cabecera)]
            lineas += ["| " + " | ".join(str(f[c]) for c in cabecera) + " |" for f in r["tabla"]]
        lineas.append("")
    lineas += ["## RNF que no se miden con las pruebas", "", "| RNF | Criterio | Por qué / cómo se verifica |",
               "|---|---|---|"]
    lineas += [f"| {rnf} | {criterio} | {motivo} |" for rnf, criterio, motivo in FUERA_DE_LOCAL]
    INFORME.parent.mkdir(exist_ok=True)
    INFORME.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    return INFORME


if __name__ == "__main__":
    print(f"Informe escrito en {generar().relative_to(RAIZ)}")

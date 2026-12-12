"""RNF-PER-04: 20 usuarios simultáneos contra la API (fase 6).

Cada usuario virtual inicia sesión como Bodeguero y repite, sin pausa entre peticiones:
- consulta del catálogo de un proveedor  (GET  /aba/proveedores?cmbProveedor=RUC)   → umbral 0,5 s
- localización de un artículo            (POST /inv/articulos/localizar)            → umbral 0,5 s
- cada 5 vueltas, un pedido completo: crear borrador y agregar una línea (preparación, no se mide)
  y emitirlo                              (POST /aba/pedidos/{codigo}/emitir)        → umbral 1 s

El criterio se evalúa con el percentil 95 de cada tipo y sin errores. El resultado queda en
informes/datos/RNF-PER-04.json (lo lee herramientas/informe_rnf.py).

Uso (la API debe estar corriendo con datos de demostración):
    python herramientas/carga_rnf_per_04.py --url http://127.0.0.1:8000 --minutos 10
    python herramientas/carga_rnf_per_04.py --url http://127.0.0.1:8000 --minutos 1   # corrida corta
"""
from __future__ import annotations

import argparse
import asyncio
import json
import statistics
import sys
import time
from datetime import datetime
from pathlib import Path

import httpx

RAIZ = Path(__file__).resolve().parents[1]
SALIDA = RAIZ / "informes" / "datos" / "RNF-PER-04.json"
USUARIO, CONTRASENA = "bodeguero", "Bodeguero#2026"
PROVEEDORES = ["0190012345001", "0190067890001"]
ARTICULOS = {"0190012345001": "FLT-002", "0190067890001": "SUS-001"}
TERMINOS = ["FLT-001", "filtro", "BUJ-001", "amortiguador", "LUB-002"]
UMBRALES = {"consulta_catalogo": 0.5, "localizar_articulo": 0.5, "emitir_pedido": 1.0}


async def _medir(tiempos, errores, tipo, coro):
    inicio = time.perf_counter()
    try:
        r = await coro
        ok = r.status_code == 200
    except httpx.HTTPError:
        ok, r = False, None
    tiempos[tipo].append(time.perf_counter() - inicio)
    if not ok:
        errores[tipo] += 1
    return r if ok else None


async def usuario(n: int, cliente: httpx.AsyncClient, fin: float, tiempos, errores) -> None:
    r = await cliente.post("/seg/sesion", json={"nombreUsuario": USUARIO, "contrasena": CONTRASENA})
    r.raise_for_status()
    cab = {"Authorization": f"Bearer {r.json()['token']}"}
    vuelta = 0
    while time.monotonic() < fin:
        ruc = PROVEEDORES[(n + vuelta) % 2]
        await _medir(tiempos, errores, "consulta_catalogo",
                     cliente.get("/aba/proveedores", params={"cmbProveedor": ruc}, headers=cab))
        await _medir(tiempos, errores, "localizar_articulo",
                     cliente.post("/inv/articulos/localizar",
                                  json={"txtTerminoBusqueda": TERMINOS[(n + vuelta) % 5]}, headers=cab))
        if vuelta % 5 == 0:
            borrador = await cliente.post("/aba/pedidos", json={"cmbProveedorDestinatario": ruc}, headers=cab)
            codigo = borrador.json().get("codigoPedido")
            if codigo:
                await cliente.post(f"/aba/pedidos/{codigo}/lineas", headers=cab,
                                   json={"cmbArticuloCatalogo": ARTICULOS[ruc], "txtCantidadSolicitada": 1})
                await _medir(tiempos, errores, "emitir_pedido",
                             cliente.post(f"/aba/pedidos/{codigo}/emitir", headers=cab))
            else:
                errores["emitir_pedido"] += 1
        vuelta += 1


def _p95(valores: list[float]) -> float:
    return statistics.quantiles(valores, n=20)[-1] if len(valores) >= 2 else (valores[0] if valores else 0.0)


async def correr(url: str, usuarios: int, segundos: float) -> dict:
    tiempos = {t: [] for t in UMBRALES}
    errores = {t: 0 for t in UMBRALES}
    limites = httpx.Limits(max_connections=usuarios * 2, max_keepalive_connections=usuarios * 2)
    async with httpx.AsyncClient(base_url=url, timeout=30, limits=limites) as cliente:
        fin = time.monotonic() + segundos
        await asyncio.gather(*(usuario(n, cliente, fin, tiempos, errores) for n in range(usuarios)))
    resultado = {"usuarios": usuarios, "segundos": segundos, "fecha": datetime.now().isoformat(timespec="seconds"),
                 "tipos": {}}
    for tipo, valores in tiempos.items():
        p95 = _p95(valores)
        resultado["tipos"][tipo] = {
            "peticiones": len(valores), "errores": errores[tipo], "umbral_s": UMBRALES[tipo],
            "mediana_s": round(statistics.median(valores), 4) if valores else None,
            "p95_s": round(p95, 4), "max_s": round(max(valores), 4) if valores else None,
            "cumple": bool(valores) and errores[tipo] == 0 and p95 < UMBRALES[tipo],
        }
    resultado["cumple"] = all(t["cumple"] for t in resultado["tipos"].values())
    return resultado


def guardar(resultado: dict, salida: Path = SALIDA) -> None:
    salida.parent.mkdir(parents=True, exist_ok=True)
    salida.write_text(json.dumps(resultado, indent=2, ensure_ascii=False), encoding="utf-8")


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--url", default="http://127.0.0.1:8000")
    p.add_argument("--usuarios", type=int, default=20)
    p.add_argument("--minutos", type=float, default=10)
    p.add_argument("--salida", type=Path, default=SALIDA)
    a = p.parse_args()
    print(f"RNF-PER-04: {a.usuarios} usuarios durante {a.minutos:g} min contra {a.url} ...")
    resultado = asyncio.run(correr(a.url, a.usuarios, a.minutos * 60))
    guardar(resultado, a.salida)
    for tipo, t in resultado["tipos"].items():
        print(f"  {tipo:20} {t['peticiones']:6} peticiones, {t['errores']} errores, mediana {t['mediana_s']} s, "
              f"p95 {t['p95_s']} s (umbral {t['umbral_s']} s) → {'cumple' if t['cumple'] else 'NO cumple'}")
    print(f"Resultado guardado en {a.salida}")
    return 0 if resultado["cumple"] else 1


if __name__ == "__main__":
    sys.exit(main())

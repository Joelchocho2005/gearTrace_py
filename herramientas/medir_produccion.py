"""Mide en producción los tiempos que la ERS pide y que solo se pueden comprobar con el despliegue real.

  RNF-PER-01  Localizar artículo responde en ≤ 2 s (incluye encender el LED por el túnel de ngrok).
  RNF-DIS-01  Si el LED no contesta, la API avisa a los 2 s y la búsqueda sigue (se ve en «ledEncendido»).
  Inicio de sesión y /salud, como referencia de la latencia de Railway y Supabase.

Uso (desde la raíz del repositorio, con el entorno virtual activo):

  python herramientas/medir_produccion.py --api https://<tu-api>.up.railway.app \
      --usuario bodeguero --contrasena '<su contraseña>' --repeticiones 10

La contraseña también puede ir en la variable GEARTRACE_CONTRASENA. Cada búsqueda enciende un LED real
y al final se confirma el retiro, así la tira queda apagada. Se guarda un JSON en informes/datos/.
La voz (≤ 3 s) se mide aparte, en la consola de Alexa (ver DESPLIEGUE.md).
"""
from __future__ import annotations

import argparse
import json
import os
import statistics
import time
from datetime import datetime
from pathlib import Path

import httpx

LIMITE_LOCALIZAR_SEG = 2.0
RAIZ = Path(__file__).resolve().parent.parent


def _medir(cliente: httpx.Client, metodo: str, ruta: str, **kwargs) -> tuple[float, httpx.Response]:
    inicio = time.perf_counter()
    respuesta = cliente.request(metodo, ruta, **kwargs)
    return time.perf_counter() - inicio, respuesta


def _resumen(tiempos: list[float]) -> dict:
    ordenados = sorted(tiempos)
    p95 = ordenados[max(0, round(0.95 * len(ordenados)) - 1)]
    return {"n": len(tiempos), "min": round(min(tiempos), 3), "mediana": round(statistics.median(tiempos), 3),
            "p95": round(p95, 3), "max": round(max(tiempos), 3)}


def main() -> int:
    argumentos = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    argumentos.add_argument("--api", required=True, help="URL pública de la API (Railway)")
    argumentos.add_argument("--usuario", default="bodeguero")
    argumentos.add_argument("--contrasena", default=os.environ.get("GEARTRACE_CONTRASENA"))
    argumentos.add_argument("--termino", default="FLT-001", help="artículo con caja y LED asignados")
    argumentos.add_argument("--repeticiones", type=int, default=10)
    a = argumentos.parse_args()
    if not a.contrasena:
        argumentos.error("falta --contrasena (o la variable GEARTRACE_CONTRASENA)")

    with httpx.Client(base_url=a.api.rstrip("/"), timeout=15) as cliente:
        _medir(cliente, "GET", "/salud")  # despierta el servicio si estaba en reposo; no se cuenta
        salud = [_medir(cliente, "GET", "/salud")[0] for _ in range(a.repeticiones)]

        t_sesion, r = _medir(cliente, "POST", "/seg/sesion",
                             json={"nombreUsuario": a.usuario, "contrasena": a.contrasena})
        if r.status_code != 200 or not r.json().get("token"):
            print(f"No se pudo iniciar sesión ({r.status_code}): {r.text[:200]}")
            return 1
        cabeceras = {"Authorization": f"Bearer {r.json()['token']}"}

        localizar, sin_led, indices = [], 0, set()
        for _ in range(a.repeticiones):
            t, r = _medir(cliente, "POST", "/inv/articulos/localizar",
                          json={"txtTerminoBusqueda": a.termino}, headers=cabeceras)
            cuerpo = r.json()
            if cuerpo.get("vista") != "mostrarUbicacionExacta":
                print(f"La búsqueda de «{a.termino}» no encontró el artículo: {cuerpo.get('texto')}")
                return 1
            localizar.append(t)
            if not cuerpo.get("ledEncendido"):
                sin_led += 1
            if cuerpo.get("indiceLed") is not None:
                indices.add(cuerpo["indiceLed"])
        for indice in indices:  # deja la tira apagada
            cliente.post(f"/inv/indicadores/{indice}/confirmar-retiro", headers=cabeceras)

    resultado = {
        "fecha": datetime.now().isoformat(timespec="seconds"),
        "api": a.api,
        "salud": _resumen(salud),
        "iniciar_sesion_seg": round(t_sesion, 3),
        "localizar": _resumen(localizar),
        "localizar_sin_led": sin_led,
        "limite_seg": LIMITE_LOCALIZAR_SEG,
        "cumple_RNF_PER_01": max(localizar) <= LIMITE_LOCALIZAR_SEG,
    }
    # Campos que lee herramientas/informe_rnf.py para la fila «RNF-PER-01 (producción)»
    loc = resultado["localizar"]
    resultado.update({
        "rnf": "RNF-PER-01 (producción)", "titulo": "Localizar artículo con LED real por Internet",
        "criterio": f"Localizar + encender el LED en ≤ {LIMITE_LOCALIZAR_SEG:g} s",
        "metodo": f"{loc['n']} búsquedas de «{a.termino}» contra la API de Railway, con el LED de la Raspberry "
                  "por el túnel de ngrok, medidas desde el PC",
        "resultado": f"mediana {loc['mediana']} s, p95 {loc['p95']} s, máximo {loc['max']} s"
                     + (f"; {sin_led} sin LED" if sin_led else ""),
        "cumple": resultado["cumple_RNF_PER_01"],
        "prueba": "herramientas/medir_produccion.py",
    })
    destino = RAIZ / "informes" / "datos" / "RNF-PER-01-produccion.json"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(json.dumps(resultado, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"/salud          mediana {resultado['salud']['mediana']} s, máx. {resultado['salud']['max']} s")
    print(f"Iniciar sesión  {resultado['iniciar_sesion_seg']} s")
    print(f"Localizar + LED mediana {resultado['localizar']['mediana']} s, p95 {resultado['localizar']['p95']} s, "
          f"máx. {resultado['localizar']['max']} s (límite {LIMITE_LOCALIZAR_SEG} s)")
    if sin_led:
        print(f"Aviso: en {sin_led} de {len(localizar)} búsquedas el LED no respondió (revise ngrok y la Raspberry).")
    print("RNF-PER-01:", "CUMPLE" if resultado["cumple_RNF_PER_01"] else "NO CUMPLE", f"→ {destino.relative_to(RAIZ)}")
    return 0 if resultado["cumple_RNF_PER_01"] else 2


if __name__ == "__main__":
    raise SystemExit(main())

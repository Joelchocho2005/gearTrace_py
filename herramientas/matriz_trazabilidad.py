"""Genera informes/matriz-trazabilidad.md (fase 6): por cada CU, RF → flujo → clases → archivos → pruebas.

No hay que mantener la matriz a mano:
- las clases de cada CU salen de docs/secuencias.md (las que aparecen en su diagrama de secuencia) y
  su archivo, de la misma regla que usa tests/test_nombres_diagrama.py;
- las pruebas se encuentran leyendo tests/ con `ast` y la convención de nombres que ya siguen:
  el CU va en el archivo o en el nombre (`inv_07`, `ser_04`, `aba_05`, `fin_01`, `ext_01`) y el flujo en
  el nombre (`basico`, `alt_3_2`, `ex_4_1`). En tests/gui/, una prueba sin ALT/EX es del flujo básico.

tests/test_trazabilidad.py comprueba que cada flujo tenga al menos una prueba de API y una de GUI.

    python herramientas/matriz_trazabilidad.py
"""
from __future__ import annotations

import ast
import json
import re
from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
INFORME = RAIZ / "informes" / "matriz-trazabilidad.md"
CATALOGO = json.loads((RAIZ / "docs" / "clases.json").read_text(encoding="utf-8"))
SIGLA_DE = {c["clase"]: (s, c["subpaquete"]) for s, m in CATALOGO.items() for c in m["clases"]}


@dataclass
class Flujo:
    id: str            # "Básico", "ALT 3.2", "EX 4.1"
    descripcion: str
    rf: str            # RF de la ERS (casos-de-uso.md da los RF por CU; se anota el paso cuando lo nombra)
    gui: bool = True   # el flujo tiene pantalla (la voz no)


@dataclass
class Caso:
    clave: str         # inv_07
    codigo: str        # CU-INV-07
    nombre: str
    integrante: str
    modulo: str
    rf: str
    secuencias: list[str]           # títulos de docs/secuencias.md que lo describen
    flujos: list[Flujo]
    extra_clases: list[str] = field(default_factory=list)
    rnf: list[str] = field(default_factory=list)


CASOS = [
    Caso("inv_07", "CU-INV-07", "Localizar artículo", "Joel Chocho", "INV", "RF-INV-07, RF-INV-08, RF-INV-09",
         ["CU-INV-07 Localizar artículo, escenario web"],
         [Flujo("Básico", "Ubicación exacta (estante/caja), stock, LED encendido y auditoría", "RF-INV-07, RF-INV-08, RF-INV-09"),
          Flujo("EX 2.1", "Consulta vacía: pide el nombre o el código", "RF-INV-07"),
          Flujo("EX 3.1", "No encontrado: búsqueda fallida en auditoría, sin LED", "RF-INV-07"),
          Flujo("ALT 3.2", "Stock ≤ mínimo: aviso de inventario crítico", "RF-INV-08"),
          Flujo("EX 4.1", "LED sin respuesta en 2 s: aviso y la búsqueda sigue", "RF-INV-09")],
         extra_clases=["ControladorValidarRol", "ControladorActivarIndicadorLed", "ControladorApagarIndicadorLed",
                       "InBoundTemporizadorLed"],
         rnf=["RNF-PER-01", "RNF-DIS-01", "RNF-USA-01"]),
    Caso("ext_01", "CU-EXT-01", "Interacción por comandos de voz (invoca CU-INV-07)", "Joel Chocho", "INV",
         "RF-INV-07, RF-INV-08, RF-INV-09", ["CU-INV-07 Localizar artículo por voz (Alexa)"],
         [Flujo("Básico", "La skill entrega la pieza y GearTrace responde la ubicación por voz", "RF-INV-07", gui=False),
          Flujo("EX 2.1", "Comando no reconocido: pide repetir", "RF-INV-07", gui=False),
          Flujo("EX 5.1", "Repuesto inexistente: «no encontrado», sin LED", "RF-INV-07", gui=False),
          Flujo("EX 5.2", "Controlador LED no disponible: ubicación sin luz y advertencia", "RF-INV-09", gui=False)],
         rnf=["RNF-PER-02"]),
    Caso("ser_04", "CU-SER-04", "Registrar orden de trabajo", "Leonardo Sánchez", "SER", "RF-SER-03, RF-SER-04, RF-SER-05",
         ["CU-SER-04 Registrar orden de trabajo"],
         [Flujo("Básico", "Placa → vehículo y mecánicos → OT OT-YYYY-NNN «En Diagnóstico»", "RF-SER-04, RF-SER-05"),
          Flujo("ALT 2.1", "Vehículo no registrado: aviso para registrarlo (la pantalla de registro no se implementa)", "RF-SER-03"),
          Flujo("EX 3.1", "Orden activa: «El vehículo ya tiene la orden … activa»", "RF-SER-04"),
          Flujo("EX 4.1", "Sin mecánicos disponibles", "RF-SER-05"),
          Flujo("ALT 7.1", "Datos incompletos: pide completarlos", "RF-SER-04"),
          Flujo("ALT 7.2", "Kilometraje menor al último: pide confirmar", "RF-SER-04")],
         extra_clases=["ControladorValidarRol"], rnf=["RNF-USA-01"]),
    Caso("aba_05", "CU-ABA-05", "Crear pedido de reposición", "Josué Ordóñez", "ABA", "RF-ABA-02, RF-ABA-05",
         ["CU-ABA-05 Crear pedido de reposición"],
         [Flujo("Básico", "Proveedor → catálogo → líneas → pedido «Generado» y PDF", "RF-ABA-02, RF-ABA-05"),
          Flujo("ALT 3.1", "Cantidad no válida: debe ser entero positivo", "RF-ABA-05"),
          Flujo("ALT 3.2", "Artículo duplicado: suma la cantidad", "RF-ABA-05"),
          Flujo("EX 5.1", "Sin artículos: no se emite", "RF-ABA-05"),
          Flujo("EX 7.1", "Error de BD: aviso sin perder datos en pantalla", "RF-ABA-05")],
         extra_clases=["ControladorValidarRol", "Proveedor"], rnf=["RNF-COM-01", "RNF-PER-04", "RNF-USA-01"]),
    Caso("fin_01", "CU-FIN-01", "Emitir factura interna", "Diego Añazco", "FIN", "RF-FIN-01, RF-FIN-02, RF-FIN-03",
         ["CU-FIN-01 Emitir factura interna"],
         [Flujo("Básico", "OT concluida → cargos de servicio y repuestos → comprobante «Pendiente de Cobro» y PDF",
                "RF-FIN-01, RF-FIN-02, RF-FIN-03"),
          Flujo("ALT 4.1", "OT no concluida: «La OT debe estar en estado Concluido»", "RF-FIN-01"),
          Flujo("ALT 6.1", "Sin repuestos: se omite ese cargo", "RF-FIN-02")],
         extra_clases=["ControladorValidarRol", "ControladorAuditoria", "Cargo"],
         rnf=["RNF-SEC-02", "RNF-SEC-03", "RNF-COM-01", "RNF-USA-01"]),
]

# Pruebas de voz cuyo nombre no lleva el flujo (tests/api/test_cu_ext_01_alexa.py)
ALEXA = {
    "test_alexa_encontrado_con_ubicacion_y_led": ("ext_01", "Básico"),
    "test_alexa_no_encontrado_sin_led": ("ext_01", "EX 5.1"),
    "test_alexa_led_caido_avisa_y_da_la_ubicacion": ("ext_01", "EX 5.2"),
    "test_alexa_slot_vacio_pide_repetir": ("ext_01", "EX 2.1"),
    "test_alexa_intent_no_reconocido_pide_repetir": ("ext_01", "EX 2.1"),
    "test_alexa_stock_bajo_avisa_inventario_critico": ("inv_07", "ALT 3.2"),
}
# Pruebas de extremo a extremo del flujo básico con nombre propio
OTRAS_BASICAS = {
    "test_localizar_enciende_el_led_y_queda_en_led_local_db": "inv_07",
    "test_localizar_entrega_la_posicion_del_led": "inv_07",
    "test_seleccionar_proveedor_con_ruc_trae_su_catalogo": "aba_05",
    "test_seleccionar_proveedor_lista_proveedores_activos": "aba_05",
}


def archivo_de(clase: str) -> str:
    sigla, sub = SIGLA_DE[clase]
    if sub == "Vista" and clase.startswith("Vista"):
        return f"geartrace_web/{sigla}/Vista/{clase}.py"
    return f"geartrace_api/geartrace/{sigla}/{sub}/{clase}.py"


def clases_de(caso: Caso) -> list[str]:
    texto = (RAIZ / "docs" / "secuencias.md").read_text(encoding="utf-8")
    secciones = {s.splitlines()[0]: s for s in re.split(r"\n## ", texto)[1:]}
    encontradas: set[str] = set(caso.extra_clases)
    for titulo in caso.secuencias:
        seccion = next(v for k, v in secciones.items() if k.startswith(titulo))
        encontradas |= set(re.findall(r"\b([A-Z][A-Za-z]+)\b", seccion)) & SIGLA_DE.keys()
    orden = {"Vista": 0, "Controlador": 1, "Modelo": 2}
    return sorted(encontradas, key=lambda c: (orden[SIGLA_DE[c][1]], not c.startswith("Vista"), c))


def pruebas() -> list[tuple[str, str, str]]:
    """[(ruta relativa, nombre de la prueba, tipo)] con tipo api | gui | otra."""
    resultado = []
    for archivo in sorted((RAIZ / "tests").rglob("test_*.py")):
        rel = archivo.relative_to(RAIZ).as_posix()
        tipo = "gui" if "/gui/" in rel else ("api" if "/api/" in rel else "otra")
        for nodo in ast.parse(archivo.read_text(encoding="utf-8")).body:
            if isinstance(nodo, ast.FunctionDef) and nodo.name.startswith("test_"):
                resultado.append((rel, nodo.name, tipo))
    return resultado


def clasificar(rel: str, nombre: str) -> tuple[str | None, str | None]:
    """(clave del CU, flujo) de una prueba, o (None, None) si no es de un flujo."""
    if nombre in ALEXA:
        return ALEXA[nombre]
    if nombre in OTRAS_BASICAS:
        return OTRAS_BASICAS[nombre], "Básico"
    claves = [c.clave for c in CASOS]
    caso = next((c for c in claves if c in nombre), None) or next((c for c in claves if c in Path(rel).name), None)
    if caso is None:
        return None, None
    m = re.search(r"_(alt|ex)_(\d+)_(\d+)", nombre)
    if m:
        return caso, f"{m.group(1).upper()} {m.group(2)}.{m.group(3)}"
    if "basico" in nombre or ("/gui/" in rel and Path(rel).name.startswith("test_gui_")):
        return caso, "Básico"
    return caso, None  # del CU, pero no de un flujo (roles, robustez, apagado del LED)


def construir() -> tuple[dict, list[str]]:
    """{clave: {flujo: {"api": [...], "gui": [...]}, None: [...]}} y la lista de huecos."""
    mapa = {c.clave: {f.id: {"api": [], "gui": []} for f in c.flujos} | {None: []} for c in CASOS}
    for rel, nombre, tipo in pruebas():
        caso, flujo = clasificar(rel, nombre)
        if caso is None:
            continue
        ref = f"`{Path(rel).name}::{nombre}`"
        if flujo is None or flujo not in mapa[caso]:
            mapa[caso][None].append(ref)
        else:
            mapa[caso][flujo]["gui" if tipo == "gui" else "api"].append(ref)
    huecos = []
    for c in CASOS:
        for f in c.flujos:
            if not mapa[c.clave][f.id]["api"]:
                huecos.append(f"{c.codigo} {f.id}: sin prueba de API")
            if f.gui and not mapa[c.clave][f.id]["gui"]:
                huecos.append(f"{c.codigo} {f.id}: sin prueba de GUI")
    return mapa, huecos


def generar() -> tuple[Path, list[str]]:
    mapa, huecos = construir()
    rnf = {}
    datos = RAIZ / "informes" / "datos"
    for archivo in datos.glob("RNF-*.json") if datos.is_dir() else []:
        rnf[archivo.stem] = json.loads(archivo.read_text(encoding="utf-8"))
    total_flujos = sum(len(c.flujos) for c in CASOS)
    lineas = [
        "# Matriz de trazabilidad",
        "",
        "Generada por `herramientas/matriz_trazabilidad.py` (no editar a mano): las clases salen de "
        "`docs/secuencias.md` y las pruebas, de leer `tests/`. `tests/test_trazabilidad.py` falla si un flujo "
        "queda sin prueba de API o de GUI.",
        "",
        f"- Casos de uso: {len(CASOS)} (los 4 del grupo y la variante por voz de CU-INV-07).",
        f"- Flujos (básico, ALT y EX de `docs/casos-de-uso.md`): {total_flujos}; sin prueba: **{len(huecos)}**.",
        "- RF por paso: `docs/casos-de-uso.md` da los RF de cada CU y nombra alguno en un paso (ALT 2.1 de SER, "
        "paso 9 de FIN). El reparto de los demás RF por flujo es una propuesta a confirmar por el grupo "
        "(se cambia en `CASOS`, dentro del generador).",
        "",
    ]
    for integrante in dict.fromkeys(c.integrante for c in CASOS):
        lineas += [f"## {integrante}", ""]
        for c in (c for c in CASOS if c.integrante == integrante):
            lineas += [f"### {c.codigo} {c.nombre} · {c.rf}", "",
                       "| Flujo | RF | Qué verifica | Pruebas de API | Pruebas de GUI |", "|---|---|---|---|---|"]
            for f in c.flujos:
                api = "<br>".join(mapa[c.clave][f.id]["api"]) or "❌ falta"
                gui = "<br>".join(mapa[c.clave][f.id]["gui"]) or ("— (sin pantalla: voz)" if not f.gui else "❌ falta")
                lineas.append(f"| {f.id} | {f.rf} | {f.descripcion} | {api} | {gui} |")
            if mapa[c.clave][None]:
                lineas += ["", "Otras pruebas del CU (roles, robustez, apagado del LED): " + ", ".join(mapa[c.clave][None])]
            lineas += ["", "| Clase del diagrama | Subpaquete | Archivo |", "|---|---|---|"]
            for clase in clases_de(c):
                lineas.append(f"| `{clase}` | {SIGLA_DE[clase][1]} | `{archivo_de(clase)}` |")
            if c.rnf:
                lineas += ["", "| RNF | Resultado medido | Estado |", "|---|---|---|"]
                for clave in c.rnf:
                    r = rnf.get(clave)
                    if clave == "RNF-PER-04" and r:
                        resultado = "; ".join(f"{k.replace('_', ' ')} p95 {v['p95_s'] * 1000:.0f} ms" for k, v in r["tipos"].items())
                        estado = "✅" if r["cumple"] else "❌"
                    elif r:
                        resultado, estado = r["resultado"], {True: "✅", False: "❌", "parcial": "🟡"}.get(r["cumple"], "⏳")
                    elif clave == "RNF-PER-02":
                        resultado, estado = "se mide con el Echo real (PRUEBA-LOCAL.md)", "↗"
                    else:
                        resultado, estado = "sin medición (correr herramientas/pruebas.sh)", "⏳"
                    lineas.append(f"| {clave} | {resultado} | {estado} |")
            lineas.append("")
    if huecos:
        lineas += ["## Flujos sin prueba", ""] + [f"- {h}" for h in huecos] + [""]
    INFORME.parent.mkdir(exist_ok=True)
    INFORME.write_text("\n".join(lineas), encoding="utf-8")
    return INFORME, huecos


if __name__ == "__main__":
    ruta, huecos = generar()
    print(f"Matriz escrita en {ruta.relative_to(RAIZ)}; flujos sin prueba: {len(huecos)}")
    for h in huecos:
        print("  -", h)

"""Genera el esqueleto de clases de GearTrace a partir de docs/clases.json.

Uso (desde la raíz del repositorio):
    python herramientas/generar_esqueleto.py            # crea solo los archivos que faltan
    python herramientas/generar_esqueleto.py --simular  # muestra qué crearía, sin escribir

Nunca sobrescribe un archivo existente: sirve para regenerar las clases nuevas si
cambia el diagrama. Las clases de "paquetes externos" no se generan en el módulo
que las usa, porque viven en su módulo dueño.

Destinos:
    VistaX               -> geartrace_web/<mod>/Vista/VistaX.py
    InBoundX / OutBoundX -> geartrace_api/geartrace/<mod>/Vista/
    ControladorX         -> geartrace_api/geartrace/<mod>/Controlador/
    Entidades (Modelo)   -> geartrace_api/geartrace/<mod>/Modelo/
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CATALOGO = RAIZ / "docs" / "clases.json"

# Tipos UML -> Python (docs/clases-por-modulo.md, "Notación")
TIPOS_UML = {
    "String": ("str", None),
    "int": ("int", None),
    "decimal": ("Decimal", "from decimal import Decimal"),
    "Date": ("date", "from datetime import date"),
    "boolean": ("bool", None),
}

# Fase en la que se implementa cada operación (según fases/fase-N-*.md).
# Clave: clase -> fase para toda la clase, o (clase, operación) -> fase.
# Lo que no aparece se implementa en la fase 8 (resto de casos de uso).
FASE_POR_CLASE = {
    # Fase 3: controladores de los 4 CU y SEG
    "ControladorIniciarSesion": 3,
    "ControladorCerrarSesion": 3,
    "ControladorValidarRol": 3,
    "ControladorAuditoria": 3,
    "InBoundFacturacionElectronica": 3,
    "OutBoundFacturacionElectronica": 3,
    # Fase 4: pantallas de los 4 CU, inicio y cierre de sesión
    "VistaLocalizarArticulo": 4,
    "VistaRegistrarOrdenTrabajo": 4,
    "VistaCrearPedidoReposicion": 4,
    "VistaEmitirFacturaInterna": 4,
    "VistaIniciarSesion": 4,
    "VistaCerrarSesion": 4,
    # Fase 5: tira LED, apagado automático y voz
    "OutBoundTiraLed": 5,
    "InBoundTemporizadorLed": 5,
    "InBoundInterpreteVoz": 5,
    "OutBoundInterpreteVoz": 5,
    "ControladorApagarIndicadorLed": 5,
}
FASE_POR_OPERACION = {
    # Fase 2: operaciones del Modelo usadas por los 4 CU
    ("Articulo", "consultarCoincidencias"): 2,
    ("Articulo", "esStockBajo"): 2,
    ("Caja", "consultarPorArticulo"): 2,
    ("IndicadorLED", "consultarPorCaja"): 2,
    ("Vehiculo", "consultarPorPlaca"): 2,
    ("OrdenDeTrabajo", "consultarOrdenActiva"): 2,
    ("OrdenDeTrabajo", "consultarUltimoKilometraje"): 2,
    ("Mecanico", "consultarDisponibles"): 2,
    ("PedidoReposicion", "calcularTotal"): 2,
    ("PedidoReposicion", "tieneLineas"): 2,
    ("PedidoReposicion", "emitir"): 2,
    ("PedidoReposicion", "guardar"): 2,
    ("LineaPedido", "sumarCantidad"): 2,
    ("Comprobante", "obtenerOrdenesFacturadas"): 2,
    ("Comprobante", "consolidarCargos"): 2,
    ("Comprobante", "guardar"): 2,
    # Fase 3: controladores de los 4 CU
    ("ControladorLocalizarArticulo", "localizarArticulo"): 3,
    ("ControladorLocalizarArticulo", "procesarComandoVoz"): 3,
    ("ControladorRegistrarOrdenTrabajo", "buscarPlaca"): 3,
    ("ControladorRegistrarOrdenTrabajo", "confirmarOrden"): 3,
    ("ControladorRegistrarOrdenTrabajo", "validarDatosOrden"): 3,
    ("ControladorRegistrarOrdenTrabajo", "generarCodigoOrden"): 3,
    ("ControladorAsignarMecanico", "asignarMecanicoDisponible"): 3,
    ("ControladorAsignarMecanico", "consultarMecanicosDisponibles"): 3,
    ("ControladorCrearPedidoReposicion", "seleccionarProveedor"): 3,
    ("ControladorCrearPedidoReposicion", "agregarArticulo"): 3,
    ("ControladorCrearPedidoReposicion", "validarCantidad"): 3,
    ("ControladorCrearPedidoReposicion", "confirmarEmitirPedido"): 3,
    ("ControladorConsultarCatalogoProveedor", "obtenerCatalogo"): 3,
    ("ControladorEmitirFacturaInterna", "solicitarOrdenesPendientes"): 3,
    ("ControladorEmitirFacturaInterna", "seleccionarOrden"): 3,
    ("ControladorEmitirFacturaInterna", "emitirComprobante"): 3,
    ("ControladorEmitirFacturaInterna", "generarPdf"): 3,
    ("ControladorConsultarAvanceServicio", "listarOrdenes"): 3,
    ("ControladorConsultarAvanceServicio", "obtenerAvance"): 3,
    ("ControladorGenerarCargoServicio", "generarCargoServicio"): 3,
    ("ControladorGenerarCargoRepuesto", "generarCargoRepuesto"): 3,
}

RE_OPERACION = re.compile(r"^(\w+)\((.*)\)$")


def parsear_operacion(texto: str) -> tuple[str, list[str]]:
    """'enviarEncendidoLed(indice, color)' -> ('enviarEncendidoLed', ['indice', 'color'])."""
    m = RE_OPERACION.match(texto.strip())
    if not m:
        raise ValueError(f"Operación con formato desconocido: {texto!r}")
    nombre, params = m.groups()
    return nombre, [p.strip() for p in params.split(",") if p.strip()]


def parsear_atributo(texto: str) -> tuple[str, str | None]:
    """'stockMinimo: int' -> ('stockMinimo', 'int'); 'txtCodigo' -> ('txtCodigo', None)."""
    if ":" in texto:
        nombre, tipo = texto.split(":", 1)
        return nombre.strip(), tipo.strip()
    return texto.strip(), None


def destino(sigla: str, clase: dict) -> tuple[Path, str]:
    """Devuelve (ruta del archivo, ruta de importación del módulo Python)."""
    nombre, sub = clase["clase"], clase["subpaquete"]
    if sub == "Vista" and nombre.startswith("Vista"):
        return (RAIZ / "geartrace_web" / sigla / "Vista" / f"{nombre}.py",
                f"{sigla}.Vista.{nombre}")
    return (RAIZ / "geartrace_api" / "geartrace" / sigla / sub / f"{nombre}.py",
            f"geartrace.{sigla}.{sub}.{nombre}")


def fase_de(clase: str, operacion: str) -> int:
    return FASE_POR_OPERACION.get((clase, operacion), FASE_POR_CLASE.get(clase, 8))


def herencias(catalogo: dict) -> dict[str, str]:
    """Generalizaciones dibujadas: {'Gerente': 'Usuario'}."""
    padres = {}
    for mod in catalogo.values():
        for rel in mod["relaciones"]:
            m = re.match(r"herencia.*?:\s*(\w+) es subclase de (\w+)", rel)
            if m:
                padres[m.group(1)] = m.group(2)
    return padres


def generar_clase(sigla: str, modulo: dict, clase: dict, dueños: dict, padres: dict) -> str:
    nombre = clase["clase"]
    sub = clase["subpaquete"]
    estereotipo = clase["estereotipo"] or "sin estereotipo"
    importaciones: set[str] = set()
    tipos_clase: dict[str, str] = {}  # nombre de clase del diagrama -> ruta de import

    inyectados: list[tuple[str, str]] = []  # (atributo, tipo) recibidos por el constructor
    lineas_init: list[str] = []
    for texto in clase["atributos"]:
        attr, tipo = parsear_atributo(texto)
        if tipo is None:
            lineas_init.append(f"        self.{attr} = None")
        elif tipo in TIPOS_UML:
            py, imp = TIPOS_UML[tipo]
            if imp:
                importaciones.add(imp)
            lineas_init.append(f"        self.{attr}: {py} | None = None")
        else:
            if tipo not in dueños:
                raise ValueError(f"{nombre}.{attr}: tipo {tipo!r} no existe en el catálogo")
            tipos_clase[tipo] = dueños[tipo]
            if tipo.startswith(("Controlador", "OutBound")):
                inyectados.append((attr, tipo))
                lineas_init.append(f"        self.{attr} = {attr}")
            else:
                lineas_init.append(f"        self.{attr}: {tipo} | None = None")

    padre = padres.get(nombre)
    if padre:
        tipos_clase.pop(padre, None)

    # Cabecera
    out = [
        f'"""{nombre}: clase del diagrama «{modulo["pestana"]}». Generado por herramientas/generar_esqueleto.py."""',
        "from __future__ import annotations",
        "",
    ]
    out += sorted(importaciones)
    if padre:
        out.append(f"from {dueños[padre]} import {padre}")
    if tipos_clase:
        out.append("from typing import TYPE_CHECKING")
        out.append("")
        out.append("if TYPE_CHECKING:")
        for t in sorted(tipos_clase):
            out.append(f"    from {tipos_clase[t]} import {t}")
    if out[-1] != "":
        out.append("")
    out.append("")

    # Clase
    out.append(f"class {nombre}({padre}):" if padre else f"class {nombre}:")
    out.append('    """')
    out.append(f"    Módulo: {modulo['paquete']} ({sigla.upper()})")
    out.append(f"    Subpaquete: {sub}")
    out.append(f"    Estereotipo: {estereotipo}")
    out.append('    """')
    out.append("")
    firma = ["self"] + [f"{a}: {t} | None = None" for a, t in inyectados]
    if len(", ".join(firma)) > 70:
        out.append("    def __init__(")
        for p in firma:
            out.append(f"        {p},")
        out.append("    ) -> None:")
    else:
        out.append(f"    def __init__({', '.join(firma)}) -> None:")
    if padre:
        out.append("        super().__init__()")
    out += lineas_init or ([] if padre else ["        pass"])

    for texto in clase["operaciones"]:
        op, params = parsear_operacion(texto)
        out.append("")
        out.append(f"    def {op}({', '.join(['self'] + params)}):")
        out.append(f'        raise NotImplementedError("Fase {fase_de(nombre, op)}")')
    out.append("")
    return "\n".join(out)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--simular", action="store_true", help="no escribe nada")
    args = parser.parse_args()

    catalogo = json.loads(CATALOGO.read_text(encoding="utf-8"))
    dueños = {c["clase"]: destino(s, c)[1] for s, m in catalogo.items() for c in m["clases"]}
    padres = herencias(catalogo)

    # Verifica que el mapa de fases solo nombra operaciones que existen
    ops = {(c["clase"], parsear_operacion(o)[0])
           for m in catalogo.values() for c in m["clases"] for o in c["operaciones"]}
    for clave in FASE_POR_OPERACION:
        if clave not in ops:
            print(f"AVISO: {clave[0]}.{clave[1]} está en FASE_POR_OPERACION pero no en el catálogo")
    for clase in FASE_POR_CLASE:
        if clase not in dueños:
            print(f"AVISO: {clase} está en FASE_POR_CLASE pero no en el catálogo")

    creados: dict[str, int] = {}
    omitidos = 0
    for sigla, modulo in catalogo.items():
        creados[sigla] = 0
        for clase in modulo["clases"]:
            ruta, _ = destino(sigla, clase)
            if ruta.exists():
                omitidos += 1
                continue
            codigo = generar_clase(sigla, modulo, clase, dueños, padres)
            if not args.simular:
                ruta.parent.mkdir(parents=True, exist_ok=True)
                init = ruta.parent / "__init__.py"
                if not init.exists():
                    init.touch()
                ruta.write_text(codigo, encoding="utf-8")
            creados[sigla] += 1

    accion = "Se crearían" if args.simular else "Creados"
    for sigla, n in creados.items():
        print(f"{sigla.upper()}: {n}")
    print(f"{accion}: {sum(creados.values())} · ya existían (sin tocar): {omitidos}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

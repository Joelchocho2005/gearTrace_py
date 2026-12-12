"""Plantillas Jinja2 del front (infraestructura).

- pagina(request, plantilla, ...): página completa con la barra lateral y la barra superior.
- renderizar_bloque(plantilla, bloque, ...): un fragmento de la plantilla de una Vista; lo usan
  las operaciones mostrar...() para responder a HTMX. Con oob=True el fragmento lleva
  hx-swap-oob y HTMX lo coloca en el elemento con el mismo id (CLAUDE.md sección 6, paso 5).
- Filtros de formato: moneda ($ 1 234,50), numero (84 500), fecha (dd/mm/aaaa hh:mm).
"""
from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal, InvalidOperation

from fastapi import Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from nucleo_web import configuracion, menu, sesion_web

plantillas = Jinja2Templates(directory=str(configuracion.RAIZ_WEB / "templates"))
entorno = plantillas.env


def _miles(entero: str) -> str:
    """Separador de miles con espacio fino (como el diseño: 80 120)."""
    signo, cifras = ("-", entero[1:]) if entero.startswith("-") else ("", entero)
    grupos = []
    while len(cifras) > 3:
        grupos.insert(0, cifras[-3:])
        cifras = cifras[:-3]
    grupos.insert(0, cifras)
    return signo + " ".join(grupos)


def moneda(valor) -> str:
    try:
        numero = Decimal(str(valor)).quantize(Decimal("0.01"))
    except (InvalidOperation, ValueError):
        return "—"
    entero, decimales = f"{numero:.2f}".split(".")
    return f"${_miles(entero)},{decimales}"


def numero(valor) -> str:
    if valor is None or valor == "":
        return "—"
    try:
        return _miles(str(int(Decimal(str(valor)))))
    except (InvalidOperation, ValueError):
        return str(valor)


def fecha(valor, con_hora: bool = True) -> str:
    if not valor:
        return "—"
    if isinstance(valor, str):
        try:
            valor = datetime.fromisoformat(valor)
        except ValueError:
            return valor
    if isinstance(valor, datetime):
        return valor.strftime("%d/%m/%Y %H:%M" if con_hora else "%d/%m/%Y")
    if isinstance(valor, date):
        return valor.strftime("%d/%m/%Y")
    return str(valor)


def capital(texto) -> str:
    texto = str(texto or "")
    return texto[:1].upper() + texto[1:]


entorno.filters.update(moneda=moneda, numero=numero, fecha=fecha, capital=capital)


def renderizar_bloque(plantilla: str, bloque: str, **contexto) -> str:
    """HTML de un bloque de la plantilla (sin la página alrededor)."""
    t = entorno.get_template(plantilla)
    return "".join(t.blocks[bloque](t.new_context(contexto)))


def renderizar_pagina(plantilla: str, **contexto) -> str:
    """HTML de la plantilla completa (página sin la barra lateral, p. ej. «Sesión cerrada»)."""
    return entorno.get_template(plantilla).render(**contexto)


def contexto_comun(request: Request) -> dict:
    datos = sesion_web.usuario(request)
    modulos = request.app.state.modulos
    return {
        "usuario": datos,
        "menu": menu.secciones(modulos, datos, request.url.path, request.app.state.pwa),
        "ruta_actual": request.url.path,
        "app_nombre": request.app.state.nombre,
        "pwa": request.app.state.pwa,
    }


def pagina(request: Request, plantilla: str, status_code: int = 200, **contexto) -> HTMLResponse:
    return plantillas.TemplateResponse(request, plantilla, {**contexto_comun(request), **contexto},
                                       status_code=status_code)

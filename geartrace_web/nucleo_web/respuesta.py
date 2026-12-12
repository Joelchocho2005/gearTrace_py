"""RespuestaApi: el JSON del Controlador como modelo Pydantic (infraestructura).

Es el parámetro `datos` que reciben las operaciones mostrar...() de las Vistas cuando el
diagrama no les da parámetros (regla 4 de CLAUDE.md). Acepta cualquier campo de la respuesta
y los expone como atributos: datos.vista, datos.texto, datos.lblUbicacionCaja...
"""
from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict


class RespuestaApi(BaseModel):
    model_config = ConfigDict(extra="allow")

    vista: str | None = None
    texto: str | None = None

    def get(self, clave: str, defecto: Any = None) -> Any:
        return getattr(self, clave, defecto)


class DatosFormulario(RespuestaApi):
    """Datos del formulario que no son atributos de la Vista (p. ej. la segunda confirmación de
    ALT 7.2). Es el parámetro `datos` de una operación on...Click() (regla 4 de CLAUDE.md)."""

"""Base de los DataTypes de entrada (`datos`, regla 4 de CLAUDE.md). Infraestructura.

La ruta siempre sobrescribe `usuario` con el Usuario autenticado por el token
(nucleo_comun.autenticacion.usuario_actual); lo que mande el cliente en ese campo se ignora.
"""
from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict
from pydantic.json_schema import SkipJsonSchema


class EntradaConUsuario(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)

    usuario: SkipJsonSchema[Any] = None

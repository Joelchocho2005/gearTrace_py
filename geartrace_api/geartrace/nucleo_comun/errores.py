"""Errores de infraestructura que la API convierte en respuestas HTTP (main.py).

Infraestructura, no es una clase del diagrama.
"""
from __future__ import annotations


class AccesoDenegado(Exception):
    """El rol del usuario no tiene el permiso que pide la operación (RNF-SEC-02) → HTTP 403."""

    def __init__(self, texto: str = "No tiene permiso para realizar esta acción.") -> None:
        super().__init__(texto)
        self.texto = texto

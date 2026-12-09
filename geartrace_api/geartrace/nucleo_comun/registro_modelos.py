"""Importa todas las entidades del Modelo para registrarlas en Base.metadata.

Lo usan Alembic, la API y las pruebas. Infraestructura, no es una clase del diagrama.
"""
import importlib
import pkgutil

import geartrace

MODULOS = ("seg", "cli", "inv", "ser", "aba", "fin")

for _sigla in MODULOS:
    _paquete = importlib.import_module(f"geartrace.{_sigla}.Modelo")
    for _info in pkgutil.iter_modules(_paquete.__path__):
        importlib.import_module(f"geartrace.{_sigla}.Modelo.{_info.name}")

from geartrace.nucleo_comun.base_datos import Base  # noqa: E402

metadata = Base.metadata

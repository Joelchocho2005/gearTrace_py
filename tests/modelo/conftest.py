"""Fixtures del Modelo: una base SQLite temporal por prueba, con o sin datos de demostración."""
from __future__ import annotations

import pytest
from sqlalchemy.orm import Session

from geartrace.nucleo_comun.base_datos import crear_motor
from geartrace.nucleo_comun.registro_modelos import metadata


@pytest.fixture(autouse=True)
def bcrypt_rapido(monkeypatch):
    """En pruebas, bcrypt con costo 4 (el costo real es el de bcrypt.gensalt())."""
    import bcrypt
    import datos_demo

    monkeypatch.setattr(datos_demo, "_cifrar",
                        lambda c: bcrypt.hashpw(c.encode(), bcrypt.gensalt(rounds=4)).decode())


@pytest.fixture
def url_temporal(tmp_path) -> str:
    return f"sqlite:///{tmp_path / 'prueba.db'}"


@pytest.fixture
def sesion(url_temporal):
    motor = crear_motor(url_temporal)
    metadata.create_all(motor)
    with Session(motor, expire_on_commit=False) as s:
        yield s
    motor.dispose()


@pytest.fixture
def sesion_demo(sesion):
    import datos_demo

    datos_demo.cargar(sesion)
    return sesion

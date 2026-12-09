"""Entorno de Alembic: usa el motor del Núcleo Común y Base.metadata de todas las entidades."""
from alembic import context

from geartrace.nucleo_comun import configuracion
from geartrace.nucleo_comun.base_datos import crear_motor
from geartrace.nucleo_comun.registro_modelos import metadata

config = context.config
url = config.attributes.get("url") or config.get_main_option("sqlalchemy.url") or configuracion.url_bd()


def correr_sin_conexion() -> None:
    context.configure(url=url, target_metadata=metadata, render_as_batch=True,
                      literal_binds=True, dialect_opts={"paramstyle": "named"})
    with context.begin_transaction():
        context.run_migrations()


def correr_con_conexion() -> None:
    motor = crear_motor(url)
    with motor.connect() as conexion:
        context.configure(connection=conexion, target_metadata=metadata, render_as_batch=True)
        with context.begin_transaction():
            context.run_migrations()
    motor.dispose()


if context.is_offline_mode():
    correr_sin_conexion()
else:
    correr_con_conexion()

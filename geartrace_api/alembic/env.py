"""Entorno de Alembic: PostgreSQL de DATABASE_URL con un esquema real por módulo.

Usa el motor del Núcleo Común y Base.metadata de todas las entidades. La tabla
alembic_version queda en el esquema public.
"""
from alembic import context

from geartrace.nucleo_comun import configuracion
from geartrace.nucleo_comun.base_datos import crear_motor
from geartrace.nucleo_comun.registro_modelos import metadata

config = context.config
url = config.attributes.get("url") or config.get_main_option("sqlalchemy.url") or configuracion.url_bd()


def _incluir_nombre(nombre, tipo, _padre) -> bool:
    """Autogenerar solo mira los seis esquemas del proyecto (y public para alembic_version)."""
    if tipo == "schema":
        return nombre in (None, "public", *configuracion.ESQUEMAS)
    if tipo == "table":
        return nombre != "alembic_version"
    return True


OPCIONES = dict(target_metadata=metadata, include_schemas=True, include_name=_incluir_nombre,
                version_table_schema="public")


def correr_sin_conexion() -> None:
    context.configure(url=url, literal_binds=True, dialect_opts={"paramstyle": "named"}, **OPCIONES)
    with context.begin_transaction():
        context.run_migrations()


def correr_con_conexion() -> None:
    motor = crear_motor(url)
    with motor.connect() as conexion:
        context.configure(connection=conexion, **OPCIONES)
        with context.begin_transaction():
            context.run_migrations()
    motor.dispose()


if context.is_offline_mode():
    correr_sin_conexion()
else:
    correr_con_conexion()

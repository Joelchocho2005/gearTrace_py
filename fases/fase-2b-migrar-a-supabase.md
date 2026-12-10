# Fase 2b · Pasar la base de SQLite a Supabase (PostgreSQL)

Úsala si ya hiciste las fases 1 y 2 con SQLite. No rehace nada: solo cambia el motor, los esquemas y lo propio de SQLite.

Antes de pegarla:
1. Copia a tu repositorio los archivos nuevos del paquete: `CLAUDE.md`, `docs/interfaces-y-despliegue.md`, `docs/pendientes-iniciales.md` y la carpeta `fases/` (reemplázalos).
2. Crea dos proyectos gratis en https://supabase.com (sin tarjeta): `geartrace` y `geartrace-pruebas`, en una región de EE. UU. Este. En cada uno, botón **Connect** → **Session pooler** → copia la cadena de conexión (URI).
3. En tu `.env` pon `DATABASE_URL=` con la cadena de `geartrace` y `DATABASE_URL_PRUEBAS=` con la de `geartrace-pruebas`, cambiando `postgresql://` por `postgresql+psycopg://` y agregando `?sslmode=require` al final. No las subas a Git.

---

Fase 2b de GearTrace: la base pasa de SQLite a PostgreSQL en Supabase con esquemas reales. Lee `CLAUDE.md` (secciones 3, 4, 5 y 9, que cambiaron) y `PENDIENTES.md`. **No rehagas lo que ya existe**: conserva las clases ORM, sus atributos, las operaciones del Modelo, `datos_demo.py` y las pruebas; cambia solo lo necesario. Muéstrame un plan corto antes de programar.

Tareas
1. Dependencias y configuración: agrega `psycopg[binary]` (versión 3 estable) a `geartrace_api/requirements.txt`. En `nucleo_comun`, el motor se crea con `DATABASE_URL` (`pool_pre_ping=True`). Quita `DB_RUTA` de `.env.ejemplo` y agrega `DATABASE_URL`, `DATABASE_URL_PRUEBAS`, `LED_CLAVE` (y deja `LED_URL`, que en producción será el dominio de ngrok). Los `PRAGMA` de SQLite solo se aplican si el dialecto es sqlite (pruebas).
2. Esquemas reales: en cada entidad, `__tablename__` sin prefijo (`inv_articulo` → `articulo`) y `__table_args__ = {"schema": "<sigla>"}` según la tabla de `CLAUDE.md` sección 4. Las FK y las relaciones se califican con el esquema (`ForeignKey("inv.caja.codigoCaja")`). La tabla de la decisión 8 pasa a `aba.proveedor_articulo`. La herencia `Gerente → Usuario` queda en `seg.gerente`. Revisa los tipos: `Numeric(10,2)`, `DateTime(timezone=True)` y `Boolean` funcionan igual en PostgreSQL.
3. Alembic: en `env.py` usa `DATABASE_URL`, `include_schemas=True` y quita `render_as_batch` (solo era para SQLite). Como la base de Supabase está vacía, **reemplaza** las migraciones de SQLite por una nueva cadena: (a) `CREATE SCHEMA IF NOT EXISTS` para `seg`, `cli`, `inv`, `ser`, `aba`, `fin`; (b) migración inicial autogenerada con todas las tablas; (c) función PL/pgSQL `seg.impedir_cambio_auditoria()` que hace `RAISE EXCEPTION 'auditoría inalterable'` y el trigger `BEFORE UPDATE OR DELETE ON seg.registro_auditoria FOR EACH ROW`. La tabla `alembic_version` queda en `public`.
4. Mueve `raspberry/iniciar_bd.sh` a `herramientas/iniciar_bd.sh` (la base ya no vive en la Raspberry): `alembic upgrade head` y luego `python datos_demo.py`, ambos contra `DATABASE_URL`. `datos_demo.py` debe seguir siendo idempotente.
5. Pruebas (`tests/conftest.py`): por defecto, SQLite en memoria con `execution_options(schema_translate_map={"seg": None, "cli": None, "inv": None, "ser": None, "aba": None, "fin": None})` para que las pruebas del Modelo sigan rápidas. Marca `postgres` (regístrala en `pytest.ini`) para las que necesitan PostgreSQL: migraciones desde cero y el trigger de auditoría; corren contra `DATABASE_URL_PRUEBAS` y se saltan con un mensaje claro si no existe. La prueba vieja del trigger de SQLite se reemplaza por la de PostgreSQL.
6. Actualiza `test_nombres_diagrama.py` solo si comprobaba nombres de tabla con prefijo.
7. En `PENDIENTES.md`: marca como resuelta la parte de SQLite, agrega "Base en Supabase (PostgreSQL) con esquemas reales desde fase 2b" y cualquier decisión nueva.

No hagas: controladores, rutas, pantallas, despliegue en Railway (es de la fase 7).

Listo cuando
- `herramientas/iniciar_bd.sh` contra `geartrace` crea los 6 esquemas y sus tablas, y carga los datos de demostración dos veces seguidas sin errores. Muéstrame la lista de tablas por esquema (consulta a `information_schema.tables`).
- En Supabase, `UPDATE` o `DELETE` sobre `seg.registro_auditoria` falla.
- `pytest -q` pasa, y `pytest -q -m postgres` pasa con `DATABASE_URL_PRUEBAS` definida.
- No queda ninguna referencia a `geartrace.db` ni a `DB_RUTA` en el código.

Al terminar: commit `fase 2b: base en Supabase (PostgreSQL) con esquemas reales`.

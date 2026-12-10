# Fase 2 · Modelo y base de datos

Aviso (10-dic-2026): la base pasó a PostgreSQL en Supabase. Si ya hiciste esta fase con SQLite, sigue con `fase-2b-migrar-a-supabase.md`. Si aún no la haces, hazla igual y luego aplica la 2b (o pídele a Claude Code que haga las dos juntas siguiendo `CLAUDE.md`).

---

Fase 2 de GearTrace: Modelo y base de datos. Lee `CLAUDE.md` (secciones 2, 3 y 4), `docs/clases-por-modulo.md` (subpaquetes Modelo y "Relaciones del Modelo" de cada módulo) y `PENDIENTES.md`. Muéstrame un plan corto antes de programar.

Objetivo: todas las entidades del Modelo de los seis módulos como clases ORM de SQLAlchemy 2.1 sobre un solo SQLite, versionadas con Alembic, más datos de demostración.

Tareas
1. En `geartrace_api/geartrace/nucleo_comun/`: configuración (lee `.env`), motor SQLite con `PRAGMA foreign_keys=ON` y `journal_mode=WAL` en cada conexión, `Base` declarativa y la sesión (dependencia de FastAPI). Esto implementa `IPersistencia`/`IBaseDatos`.
2. Convierte cada entidad de `Modelo/` (los archivos del esqueleto) en clase ORM conservando nombre de archivo, clase y atributos exactos. Nombre de tabla = prefijo del esquema + nombre en snake_case según la tabla de `CLAUDE.md` sección 4 (`inv_articulo`, `ser_orden_de_trabajo`, `seg_registro_auditoria`...). Mapea tipos: String→String, int→Integer, decimal→Numeric(10,2), Date→DateTime, boolean→Boolean. Clave primaria: el atributo identificador del diagrama (`codigo`, `codigoCaja`, `idCategoria`, `placa`, `codigoOrden`, `ruc`, `numeroComprobante`...); si una entidad no tiene uno (por ejemplo `LineaPedido`, `TransaccionTerminal`, `Gerente`), usa un `id` autoincremental y anótalo en `PENDIENTES.md`.
3. Implementa las relaciones dibujadas (composición con `cascade="all, delete-orphan"`, agregación y asociación con FK, herencia `Gerente → Usuario` con herencia de tabla unida `seg_gerente`). Las FK son las únicas columnas extra permitidas. Aplica la decisión 8 de `PENDIENTES.md` (tabla `aba_proveedor_articulo`).
4. Implementa las operaciones del Modelo que usan los 4 CU: `Articulo.consultarCoincidencias(criterio)` (por código exacto o nombre parcial, sin distinguir mayúsculas, solo activos), `Articulo.esStockBajo()` (stockActual ≤ stockMinimo), `Caja.consultarPorArticulo(codigoArticulo)`, `IndicadorLED.consultarPorCaja(codigoCaja)`, `Vehiculo.consultarPorPlaca(placa)`, `OrdenDeTrabajo.consultarOrdenActiva(placa)`, `OrdenDeTrabajo.consultarUltimoKilometraje(placa)`, `Mecanico.consultarDisponibles()`, `PedidoReposicion.calcularTotal()/tieneLineas()/emitir()/guardar()`, `LineaPedido.sumarCantidad(cantidad)`, `Comprobante.obtenerOrdenesFacturadas()/consolidarCargos(cargos)/guardar()`. Las que necesitan sesión de BD la reciben como parámetro con nombre `sesion` además de los del diagrama y lo anotas, o usan la sesión del objeto (`object_session`); elige una forma y úsala en todo el proyecto.
5. Alembic con `render_as_batch=True`, migración inicial, y una migración que cree los triggers `BEFORE UPDATE` y `BEFORE DELETE` en `seg_registro_auditoria` que lanzan `RAISE(ABORT, 'auditoría inalterable')`.
6. `raspberry/iniciar_bd.sh` y `geartrace_api/datos_demo.py`: aplica migraciones y carga datos de demostración idempotentes: roles (Gerente, Mecánico, Bodeguero, Contador, Cliente, Proveedor) con un usuario de cada uno (contraseña con bcrypt, se muestra en consola solo en desarrollo); 5 cajas (estantes A–E) con IndicadorLED índices 0–4; 3 categorías; 10 artículos (2 con stock bajo) asignados a cajas; 3 proveedores con catálogo; 3 vehículos con clientes; 3 mecánicos (uno no disponible); OT de ejemplo: una «Concluido» con actividades y repuestos, una «Concluido» sin repuestos, una «En Proceso».
7. Pruebas en `tests/modelo/` para cada operación del punto 4, sobre una BD temporal.

No hagas: controladores, rutas, pantallas.

Listo cuando
- `alembic upgrade head` crea `geartrace.db` desde cero y `iniciar_bd.sh` la llena sin errores dos veces seguidas.
- Intentar `UPDATE` o `DELETE` en `seg_registro_auditoria` falla.
- `pytest -q` pasa, incluido `test_nombres_diagrama.py`.

Al terminar: lista de tablas creadas por esquema, decisiones anotadas en `PENDIENTES.md`, y commit `fase 2: modelo ORM, migraciones y datos de demostración`.

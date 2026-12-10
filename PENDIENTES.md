# Inconsistencias y datos faltantes (detectados al armar el paquete, 2026-12-09)

Claude Code: copia esta lista al inicio de `PENDIENTES.md`. Usa la **decisión por defecto** salvo que el grupo diga otra cosa, y no inventes nada fuera de ella. Las marcadas con ❗ conviene que el grupo las confirme antes de la fase indicada.

## Contradicciones entre documentos
1. ❗ (fase 5) **Firma de OutBoundTiraLed.** El diagrama de clases y la secuencia usan `enviarEncendidoLed(indice, color)` y `enviarApagadoLed(indice)`. La interfaz LED del borrador de interfaces externas usa `enviarEncendidoLed(solicitud: SolicitudLed): RespuestaLed`. *Por defecto:* respetar la firma del diagrama de clases (es la que se califica); dentro se arma un `SolicitudLed` y se devuelve un `RespuestaLed`.
2. ❗ (fase 3) **Facturación electrónica.** El DDS dice que no hay integración tributaria y que las facturas las emite el taller, pero su tabla de componentes aún lista un "servicio de facturación electrónica simulado" y la API "REST hacia el de facturación". El diagrama FIN conserva `InBound/OutBoundFacturacionElectronica` y `procesarAutorizacion`, `procesarResultadoAnulacion`. *Por defecto:* implementar esas clases como fronteras locales sin red: `enviarComprobanteElectronico` registra que el comprobante fue emitido por el taller y no llama a nadie; `numeroAutorizacion` queda vacío. No se llaman en el flujo de CU-FIN-01. Hay que corregir la tabla de componentes del DDS.
3. **Secuencia de CU-INV-07 vs clases.** La secuencia llama directo a `Articulo`, `Caja` e `IndicadorLED`; el diagrama de clases además da al controlador `buscarArticulo` y `activarIndicadorLed`. *Por defecto:* seguir la secuencia y conservar esos atributos.
4. **Secuencia de CU-FIN-01** no dibuja el cargo por repuesto. *Por defecto:* seguir la ERS (paso 6, ALT 6.1) con `ControladorGenerarCargoRepuesto.generarCargoRepuesto(codigoOrden)`.
5. **Ubicación del servicio LED.** El borrador viejo de interfaces externas habla de la Raspberry por IP fija en la LAN y de hosting con Docker; el DDS vigente dice `127.0.0.1:8100` en la misma Raspberry y sin Docker. *Por defecto:* el DDS vigente.
6. **La ERS tiene el stack viejo** (REQ-IU-01 React SPA, REQ-IS-02 PostgreSQL 16, REQ-IS-03 Flask, 2.6 Vercel/Docker, 2.5 autorización por servicio externo de facturación). No afecta al código, pero hay que corregir la ERS (vale 5 puntos).
7. **El documento de configuración del entorno (DCE)** aún dice Python 3.12, Docker y PostgreSQL. La fase 7 deja anotados los datos reales para rehacerlo.

## Datos que faltan en el diseño
8. ❗ (fase 2) **Catálogo del proveedor.** Existe la asociación `Proveedor → Articulo`, pero ninguna tabla la guarda (la lista de tablas de `aba_` no la incluye). *Por defecto:* tabla de asociación `aba_proveedor_articulo` (sin clase propia, solo implementa la relación dibujada).
9. **Multiplicidades.** Ninguna relación del Modelo tiene multiplicidad. *Por defecto:* el todo de una composición o agregación es 1 y la parte es 0..*; las asociaciones simples son muchos a uno hacia la clase destino.
10. ❗ (fase 3) **Costo de mano de obra.** RF-FIN-02 pide calcularlo, pero el Modelo no tiene tarifa. *Por defecto:* suma de `ActividadServicio.tiempoInvertido` (horas) × `TARIFA_HORA_MANO_OBRA` (variable de entorno, ejemplo 15.00). Sin IVA (comprobante interno).
11. **Cargo por repuesto.** *Por defecto:* suma de `ActividadServicio.cantidadRepuesto × Articulo.precioUnitario` para cada `codigoRepuesto` de la OT.
12. **Formatos de código.** Solo está definido `OT-YYYY-NNN`. *Por defecto:* pedido `PED-YYYY-NNN`, comprobante `FAC-YYYY-NNN`, correlativos por año.
13. **Fecha de conclusión de la OT.** La pantalla de FIN muestra "fecha de conclusión", pero `OrdenDeTrabajo` no tiene ese atributo. *Por defecto:* no se agrega; la columna muestra `fechaIngreso` con el título «Fecha de ingreso» y se anota la diferencia.
14. **Mecánico y usuario.** `Mecanico` (SER) no está ligado a `Usuario` (SEG). No afecta a los 4 CU. *Por defecto:* sin vínculo; solo hará falta para CU-SER-06.
15. **Disponibilidad del mecánico.** La ERS no dice si `Mecanico.disponible` cambia al asignarlo. *Por defecto:* no cambia.
16. **Tiempo límite del LED.** `IndicadorLED.tiempoLimite` no tiene unidad. *Por defecto:* segundos, 30 en los datos de prueba.
17. **DataType del comando de voz.** El DDS deja pendiente el «DataType» de Alexa. *Por defecto:* `recibirComandoVoz(comando)` recibe el texto del slot (str); no se crea DataType hasta que el grupo lo defina.
18. **Operaciones sin parámetros que necesitan datos** (`localizarArticulo()`, `confirmarOrden()`, `agregarArticulo()`, `emitirComprobante()`...). *Por defecto:* reciben un único `datos` (Pydantic), según la regla 4 de CLAUDE.md.
19. **Pantallas en PNG.** No están en el repositorio: hay que exportarlas de Penpot a `docs/pantallas/`.
20. **Versiones del stack.** Son las que puso el DDS; si alguna no existe en PyPI se usa la estable más reciente y se anota.
21. **Red del laboratorio.** Falta confirmar que permite la salida del túnel de ngrok.
22. **Cambio de despliegue (10-dic-2026).** API en Railway, base PostgreSQL en Supabase con esquemas reales, Raspberry solo con el servicio LED y ngrok, tres clientes (web, PWA, escritorio). Quien hizo la fase 2 con SQLite aplica la fase 2b. La ERS ya pedía PostgreSQL (REQ-IS-02), así que ese punto deja de ser contradicción.
23. ❗ (fase 5) **Latencia del LED por Internet.** La API llama al LED a través de ngrok; hay que medir que siga en ≤ 2 s (RNF-PER-01). *Por defecto:* se mantiene el tiempo máximo de 2 s y el aviso EX 4.1.

---

# Decisiones y desviaciones por fase

## Fase 1 (2026-12-09)
- **Versiones del stack:** todas las de `CLAUDE.md` §3 existen en PyPI. Fijadas con comodín de parche (`==X.Y.*`). Resueltas: fastapi 0.165, uvicorn 0.55.0, pydantic 2.14.4, sqlalchemy 2.1.10, alembic 1.20.1, jinja2 3.1.6, pyjwt 2.15.1, bcrypt 5.1.0, weasyprint 70.0, httpx 0.29.0, ask-sdk-core 1.19.0, ask-sdk-webservice-support 1.3.3, rpi-ws281x 5.0.0, pytest 9.2.0, playwright 1.65.3, pytest-playwright 0.10.0 (no tiene versión fijada en el DDS; se usa la estable más reciente).
- **Regla 4 / decisión 18 (parámetro `datos`):** en el esqueleto, las operaciones tienen exactamente los parámetros del diagrama. `datos` se agrega en la fase en que se implementa cada operación. `test_nombres_diagrama.py` acepta como parámetros extra solo `datos` (regla 4) y `sesion` (fase 2, punto 4), siempre después de los del diagrama.
- **Herencia `Gerente → Usuario`:** en el esqueleto, `class Gerente(Usuario)` porque la generalización está dibujada.
- **Atributos sin tipo** (Vistas e InBound/OutBound): el diagrama no les da tipo; se inicializan en `None` sin anotación.
- **Atributos de tipo entidad en controladores** (`articulo: Articulo`): se declaran con tipo e inicializan en `None`. Solo los de tipo `ControladorX`/`OutBoundX` se inyectan por el constructor.
- **Aviso de Starlette sobre httpx:** la versión de Starlette que trae FastAPI 0.165 avisa que `TestClient` con `httpx` está obsoleto y sugiere `httpx2`. El stack fija httpx 0.29, así que se mantiene y el aviso se filtra en `pytest.ini`. Revisarlo si una versión futura lo quita.
- **Python en el PC de desarrollo:** el sistema trae 3.14; el `.venv` se creó con `uv venv --python 3.13` para coincidir con la Raspberry y Vercel.
- **`GET /salud` del servicio LED** responde además `"simulado": true|false` (infraestructura, útil para la barra superior de INV en la fase 4).

## Fase 2 (2026-12-09)
> ✅ La parte propia de SQLite (archivo `geartrace.db`, prefijos `xxx_` en las tablas, `PRAGMA journal_mode=WAL`, triggers `RAISE(ABORT)`, `render_as_batch`) quedó **resuelta y reemplazada en la fase 2b**. El resto de estas decisiones sigue vigente.

- **Forma única para la sesión de BD:** toda operación del Modelo que necesita la base recibe `sesion` como **último parámetro**, además de los del diagrama. Las consultas son `@classmethod` porque el controlador las invoca sin tener una instancia (`Articulo.consultarCoincidencias(criterio, sesion)`, `Caja.consultarPorArticulo(codigoArticulo, sesion)`, `IndicadorLED.consultarPorCaja(codigoCaja, sesion)`, `Vehiculo.consultarPorPlaca(placa, sesion)`, `OrdenDeTrabajo.consultarOrdenActiva(placa, sesion)`, `OrdenDeTrabajo.consultarUltimoKilometraje(placa, sesion)`, `Mecanico.consultarDisponibles(sesion)`, `Comprobante.obtenerOrdenesFacturadas(sesion)`). `guardar(sesion)` de `PedidoReposicion` y `Comprobante` hace `add` + `commit`; si falla, hace `rollback` y relanza la excepción (EX 7.1).
- **Claves primarias sin identificador en el diagrama:** `LineaPedido.id` y `TransaccionTerminal.id` (autoincrementales). `Gerente` no necesita `id`: en la herencia de tabla unida, `seg_gerente.idUsuario` es PK y FK a `seg_usuario`. `IndicadorLED.indiceLed` es la PK (0–4, sin autoincremento). La PK de `CuentaCliente` es `correo`.
- **Columnas extra (solo para relaciones dibujadas):**
  - FK con el nombre de la PK destino: `Articulo.idInventario/idCategoria/codigoCaja`, `IndicadorLED.codigoCaja`, `Cita.placa/idGerente`, `OrdenDeTrabajo.placa/idMecanico/idGerente`, `Diagnostico.codigoOrden`, `ActividadServicio.codigoOrden`, `PedidoReposicion.ruc`, `LineaPedido.codigoPedido`, `SolicitudReposicion.codigoPedido`, `Cargo.numeroComprobante`, `Pago.numeroComprobante`, `Pago.idTransaccionTerminal`, `CuentaCliente.cedulaRuc`, `SolicitudReclamo.cedulaRuc`, `NotificacionServicio.cedulaRuc`, `Usuario.idRol`, `Permiso.idRol`, `Sesion.idUsuario`, `RegistroAuditoria.idUsuario`.
  - Atributos del diagrama que funcionan como FK (no se agregan columnas): `Cargo.codigoOrden`, `LineaPedido.codigoArticulo`, `ActividadServicio.codigoRepuesto`, `AjusteStock.codigoArticulo`.
  - `Usuario.tipoUsuario`: discriminador de la herencia Gerente → Usuario (`usuario` | `gerente`).
  - Tabla de asociación `aba_proveedor_articulo (ruc, codigoArticulo)` (decisión 8).
- **Dirección de las asociaciones (decisión 9):**
  - Asociaciones sin flecha: la FK va en el lado que naturalmente referencia (Cita→Vehiculo, Cita→Gerente, OT→Gerente, OT→Mecanico, Pedido→Proveedor, SolicitudReposicion→Pedido, Usuario→Rol, RegistroAuditoria→Usuario).
  - ❗ `Vehiculo -> OrdenDeTrabajo` y `OrdenDeTrabajo -> Cargo` son uno a muchos (un vehículo tiene varias OT; una OT tiene varios cargos), no "muchos a uno hacia el destino". La FK está en OT y en Cargo, y la navegación es una colección: `Vehiculo.ordenesDeTrabajo` y `OrdenDeTrabajo.cargos`. `OrdenDeTrabajo.cargos` lo declara `Cargo` como backref, para que SER no importe FIN (regla 8).
  - `Rol ◇→ Permiso` se implementa como uno a muchos (`Permiso.idRol`), según la decisión 9. Si un mismo permiso debe pertenecer a varios roles, hará falta una tabla de asociación (fase 3 o 8).
- **Atributos de texto sin FK** (no hay relación dibujada): `Vehiculo.cedulaPropietario` (con Cliente), `Comprobante.codigoOrden` y `Comprobante.cedulaCliente`, `SolicitudReposicion.codigoArticulo`.
- **Tipos:** Date → `DateTime` (Python `datetime`), decimal → `Numeric(10,2)` (Python `Decimal`). En el esqueleto de la fase 1, Date era `date`; ahora las entidades usan `datetime`.
- **Constantes de estado** a nivel de módulo, no de clase, para no agregar atributos: `ESTADO_INICIAL`, `ESTADOS_ACTIVOS`, `ESTADO_CONCLUIDO` (OrdenDeTrabajo.py), `ESTADO_GENERADO` (PedidoReposicion.py), `ESTADO_PENDIENTE_COBRO`, `ESTADO_ANULADO` (Comprobante.py).
- **`Articulo.consultarCoincidencias`:** devuelve la lista (vacía si el criterio está vacío), primero la coincidencia exacta de código y luego por nombre. `%` y `_` se buscan como texto literal.
- **`Comprobante.obtenerOrdenesFacturadas`:** devuelve el conjunto de `codigoOrden` con comprobante no «Anulado».
- ❗ (fase 3) **Código del pedido `PED-YYYY-NNN`:** `emitir()` solo pone el estado «Generado» y `fechaEmision`. Como `codigoPedido` es la PK, el borrador necesita un código desde que se crea en `seleccionarProveedor()`. Decidir en la fase 3 si el correlativo se asigna al crear el borrador o si el borrador usa un código provisional.
- **Datos de demostración:** contraseñas `<Rol>#2026` (p. ej. `Gerente#2026`), cifradas con bcrypt y mostradas en consola solo si `GEARTRACE_ENTORNO=desarrollo` (variable nueva en `.env.ejemplo`). Stock bajo: `FRN-001` (3 ≤ 4) y `BUJ-002` (2 = 2). LED en verde `#00FF00` con `tiempoLimite=30` s. OT: OT-2026-001 «Concluido» con 3 repuestos, OT-2026-002 «Concluido» sin repuestos, OT-2026-003 «En Proceso». El rol Proveedor no tiene vínculo con la entidad `Proveedor` (no está dibujado).

## Fase 2b (2026-12-10): base en Supabase (PostgreSQL) con esquemas reales
- **Base en Supabase (PostgreSQL) con esquemas reales desde fase 2b.** Un esquema por módulo (`seg`, `cli`, `inv`, `ser`, `aba`, `fin`); `__tablename__` sin prefijo y `__table_args__ = {"schema": ...}`; FK calificadas (`inv.caja.codigoCaja`). La tabla de la decisión 8 es `aba.proveedor_articulo` y la herencia queda en `seg.gerente`. `alembic_version` queda en `public`.
- **Desarrollo con PostgreSQL local, no Supabase todavía** (indicación del grupo, 10-dic-2026). `herramientas/pg_local.sh` crea un clúster propio del usuario (sin sudo ni Docker) en `~/.local/share/geartrace-pg`, solo en `127.0.0.1`, puerto **5434** por defecto (`PG_LOCAL_PUERTO` lo cambia) para no chocar con otros PostgreSQL de los equipos del grupo. Usuario/clave `geartrace`/`geartrace` y bases `geartrace` y `geartrace_pruebas` (solo locales; esas URL de ejemplo están en `.env.ejemplo`). Pasar a Supabase = cambiar `DATABASE_URL` y `DATABASE_URL_PRUEBAS` en `.env` (con `?sslmode=require`); no hay otro cambio de código.
- **psycopg:** `psycopg[binary]==3.3.*` (3.3.10, estable más reciente; el DDS no fija versión). Se instala, pero no se dibuja en el despliegue (CLAUDE.md §3).
- **Motor:** `crear_motor(url)` con `pool_pre_ping=True`; el `PRAGMA foreign_keys=ON` solo si el dialecto es sqlite (pruebas). El motor de la aplicación ya no se crea al importar: `obtenerMotor()` lo crea la primera vez, así la API, el front y las pruebas que no tocan la base arrancan sin `DATABASE_URL`. `url_bd()` falla con un mensaje claro si falta la variable.
- **Tipos:** `Date` → `DateTime(timezone=True)` (`timestamptz`) para todas las fechas, por `type_annotation_map` en `Base`. Los `datetime` de Python siguen siendo naive (`datetime.now()`); PostgreSQL los interpreta en la zona horaria de la sesión. ❗ (fase 3) Decidir si se guardan con zona explícita (`datetime.now(timezone.utc)` o America/Guayaquil) antes de mostrar fechas en pantalla.
- **Migraciones nuevas** (reemplazan a las de SQLite): `0001` crea los 6 esquemas, `0002` todas las tablas (autogenerada), `0003` la función `seg.impedir_cambio_auditoria()` (`RAISE EXCEPTION 'auditoría inalterable'`) y el trigger `registro_auditoria_inalterable` `BEFORE UPDATE OR DELETE ... FOR EACH ROW`. `env.py` usa `include_schemas=True`, sin `render_as_batch`, e ignora `alembic_version` al autogenerar.
- **Secuencias:** la demo inserta ids explícitos (roles, usuarios, mecánicos, actividades...) y en PostgreSQL eso no avanza las secuencias `SERIAL`. `datos_demo.py` las ajusta al máximo al terminar (`_sincronizar_secuencias`, solo en PostgreSQL) para que las altas de la fase 3 no choquen con la PK. Lo cubre `test_secuencias_sincronizadas_tras_la_demo`.
- **`iniciar_bd.sh`** pasó de `raspberry/` a `herramientas/` (la base ya no vive en la Raspberry). `datos_demo.py` muestra la URL de destino con la clave oculta.
- **Pruebas:** `tests/conftest.py` (reemplaza a `tests/modelo/conftest.py`). El Modelo se prueba en SQLite en memoria con `schema_translate_map` (esquemas → ninguno). Marca `postgres` (en `pytest.ini`) para migraciones desde cero, el trigger, la carga doble de la demo y las secuencias: corren contra `DATABASE_URL_PRUEBAS`, que **se borra en cada prueba** (`DROP SCHEMA ... CASCADE`), y se saltan con mensaje si la variable no existe. La prueba de los PRAGMA de WAL se quitó. `test_nombres_diagrama.py` no comprobaba nombres de tabla: sin cambios.
- **`.env.ejemplo`:** sin `DB_RUTA`; con `DATABASE_URL`, `DATABASE_URL_PRUEBAS` y `LED_CLAVE`. `LED_URL` queda (en producción será el dominio de ngrok).
- **No se tocó `docs/`:** `docs/interfaces-y-despliegue.md` y otros pueden seguir nombrando `geartrace.db`; son documentos de contexto.

## Fase 3 (2026-12-10): controladores y API de los 4 casos de uso
Resueltas con la decisión por defecto (indicación del grupo: «resolver todo por default»).

**Convenciones**
- **Firma de los controladores:** las operaciones sin parámetros del diagrama reciben `datos` (Pydantic, regla 4 y decisión 18) y todas las que usan la base reciben `sesion` al final, igual que el Modelo: `localizarArticulo(datos, sesion)`, `procesarComandoVoz(termino, sesion)`, `buscarPlaca(datos, sesion)`, `confirmarOrden(datos, sesion)`, `validarDatosOrden(datos, sesion)`, `generarCodigoOrden(sesion)`, `asignarMecanicoDisponible(codigoOrden, sesion)`, `consultarMecanicosDisponibles(sesion)`, `listarOrdenes(sesion)`, `obtenerAvance(codigoOrden, sesion)`, `seleccionarProveedor(datos, sesion)`, `agregarArticulo(datos, sesion)`, `confirmarEmitirPedido(datos, sesion)`, `solicitarOrdenesPendientes(datos, sesion)`, `seleccionarOrden(datos, sesion)`, `emitirComprobante(datos, sesion)`, `generarPdf(comprobante, datos, sesion)`, `generarCargoServicio(codigoOrden, sesion)`, `calcularCargoServicio(sesion)` (igual para repuesto), `iniciarSesion(datos, sesion)`, `cerrarSesion(datos, sesion)`, `registrarAccion(usuario, accion, sesion)`, `filtrarAuditoria(datos, sesion)`. En el Modelo, `PedidoReposicion.emitir()` pasó a `emitir(sesion)`.
- **DataTypes de entrada** en `<mod>/entradas.py` (`EntradaX`, para no confundirlos con los «schema» `DatosX`). Los campos llevan el nombre del atributo de la Vista (`txtTerminoBusqueda`, `cmbMecanicoDisponible`...). El campo `usuario` lo pone siempre la ruta con el usuario del token.
- **Autorización en el Controlador:** cada operación empieza con `validarRol.validarRol(usuario, permiso)`, que guarda usuario, rol y la fila `Permiso` y llama a `verificarPermiso()`. Si falla, lanza `AccesoDenegado` y la API responde 403 con `"vista": "mostrarMensaje"`. La dependencia `nucleo_comun.autenticacion.usuario_actual` solo autentica (JWT válido, `Sesion` vigente y usuario activo; si no, 401).
- **Permisos por rol** (`geartrace/seg/permisos.py`, cargados por `datos_demo.py`). Como `Permiso` pertenece a un solo `Rol` (fase 2), el nombre del permiso se repite por rol.

| Permiso | Roles |
|---|---|
| `localizar_articulo` | Mecánico, Bodeguero, Gerente |
| `registrar_orden_trabajo` | Gerente |
| `crear_pedido_reposicion` | Bodeguero, Gerente |
| `emitir_factura` | Contador, Gerente (RNF-SEC-02) |

  Cliente y Proveedor no tienen ninguno todavía. ❗ (fase 8) Confirmar con la ERS 2.4 si el Gerente debe tener todos los permisos de los demás roles; aquí se le dieron los de los 4 CU.
- **Respuestas:** las alertas de negocio (ALT/EX) van con HTTP 200 y su `vista`. `"avisos"` es una lista de textos para `mostrarMensaje(texto)` (paso 11 de CU-INV-07). El dinero va como texto con 2 decimales (`"34.00"`) y las fechas en ISO.
- **Sesión:** JWT HS256 con `sub`, `rol`, `jti` (dos inicios nunca comparten token) y `exp`. Dura `JWT_HORAS_SESION` horas (8 por defecto, variable nueva). Se guarda en `Sesion.token`. `cerrarSesion` pone `fechaExpiracion = ahora`, así el token deja de valer aunque el JWT siga vigente. Un inicio correcto responde `"vista": null` porque `VistaIniciarSesion` no tiene operación para el éxito; el cliente guarda el token y entra.
- **Auditoría:** `registrarAccion` inserta y confirma al instante. El texto de la acción lleva el detalle ("Búsqueda fallida: «turbo»", "Emisión de comprobante FAC-2026-001 (OT ..., total $ ...)"). `usuario` es None en la voz y en los inicios de sesión con usuario inexistente. `filtrarAuditoria` está implementada pero **sin ruta**: `ControladorAuditoria` no tiene `validarRol` en el diagrama y la pantalla de auditoría es de otro CU (fase 8).
- **Hora del taller** (resuelve la ❗ de zona horaria de la fase 2): todas las fechas son hora local de Ecuador (UTC-5, sin horario de verano) sin zona, por `configuracion.ahora()`. En PostgreSQL cada conexión hace `SET TIME ZONE 'America/Guayaquil'`, así `timestamptz` las interpreta bien también en Railway y Supabase (que corren en UTC). Las comparaciones de fechas se hacen en SQL.
- **Correlativos** OT-YYYY-NNN, PED-YYYY-NNN y FAC-YYYY-NNN (decisión 12) con `nucleo_comun/correlativos.siguiente_codigo` (infraestructura). Con dos emisiones exactamente simultáneas, la segunda fallaría por clave duplicada; no se maneja (un solo taller).

**CU-INV-07** (decisión 3: gana la secuencia)
- ❗→ **LED:** `ControladorLocalizarArticulo` no tiene el atributo `tiraLed` (es de `ControladorActivarIndicadorLed`). Se llama `self.activarIndicadorLed.tiraLed.enviarEncendidoLed(indice, color)`, que es la flecha de la secuencia, sin inventar atributos. `activarIndicador(codigoCaja)` sigue sin usarse (fase 8).
- **EX 4.1 / RNF-DIS-01:** la llamada a la tira corre en un hilo y se espera como máximo `LED_TIEMPO_ESPERA_SEG` (2 s). Un error, `exito=False` o una espera mayor equivalen a «LED no disponible»: la ubicación se devuelve igual, con aviso. Antes de la fase 5, `OutBoundTiraLed` lanza `NotImplementedError` y la API real responde siempre con ese aviso.
- **Orden de pasos:** el término vacío (EX 2.1) se rechaza antes de `consultarCoincidencias`. Si hay varias coincidencias se usa la primera (primero la del código exacto). La auditoría se registra después del LED (ERS paso 4). Se agregan dos casos que la ERS no dibuja: artículo sin caja y caja sin indicador, ambos con aviso y sin LED.
- **Voz:** `procesarComandoVoz` no valida rol (Alexa se verifica por firma en la fase 5). `OutBoundInterpreteVoz.enviarConfirmacionVoz` solo guarda y devuelve el mensaje; la fase 5 lo envuelve en la respuesta de la skill.
- `buscarArticulo: ControladorBuscarArticulo` se inyecta, pero no se usa (decisión 3).

**CU-SER-04**
- `buscarPlaca` usa `Mecanico.consultarDisponibles()` directamente, como la secuencia. `consultarMecanicosDisponibles` existe para otras pantallas.
- **Mecánico elegido:** como `asignarMecanicoDisponible(codigoOrden)` no recibe el mecánico, `validarDatosOrden` deja en `asignarMecanico.mecanico` el que eligió el gerente, y `asignarMecanicoDisponible` lo asigna (si no hay, toma el primero disponible). No cambia `disponible` (decisión 15).
- `validarDatosOrden` vuelve a comprobar vehículo y OT activa, porque pudieron cambiar desde `buscarPlaca`. ALT 7.1 incluye «mecánico ya no disponible». En ALT 7.2, la segunda confirmación se envía con `confirmarKilometraje: true`.
- ALT 2.1 responde `permiteRegistrarVehiculo: true`; la Vista ofrece ir al registro de vehículo (CU de la fase 8). `registrarVehiculo` se inyecta, pero no se llama.
- `idGerente` de la OT es el usuario si es un `Gerente`. No se audita la creación de la OT: `ControladorRegistrarOrdenTrabajo` no tiene `auditoria` en el diagrama.

**CU-ABA-05**
- ❗→ **Borrador y código** (resuelve la ❗ de la fase 2):
  - El pedido en construcción se guarda con estado interno **«Borrador»** (`ESTADO_BORRADOR`) y código provisional `BOR-XXXXXXXX`.
  - `emitir(sesion)` le asigna `PED-YYYY-NNN`, así la numeración queda correlativa y sin huecos. Para cambiar la PK, la migración `0004` pone `ON UPDATE CASCADE` en las FK de `aba.linea_pedido` y `aba.solicitud_reposicion`.
  - Los borradores abandonados quedan en la base. ❗ (fase 8) Decidir si se limpian (p. ej. con una tarea del Planificador).
- `agregarArticulo` no tiene operación de Vista en la secuencia: responde `mostrarCatalogo` con las líneas y el total actualizados. Además rechaza artículos que no son del catálogo del proveedor y pedidos ya emitidos.
- EX 7.1: si `guardar()` falla, se vuelve a leer el borrador (sigue intacto en la base) y se devuelve con `mostrarAlertaPedido`, sin perder las líneas.
- **PDF del pedido:** el diagrama de ABA no tiene operación para el PDF. Se agregó la infraestructura `aba/documento_pdf.py` (ruta `GET /aba/pedidos/{codigo}/pdf`), que autoriza con `ControladorValidarRol` y solo da formato. ❗ Si el grupo quiere una operación en el diagrama (p. ej. `generarPdf(pedido)` en `ControladorCrearPedidoReposicion`), hay que agregarla al draw.io.
- ❗ (fase 4) **Lista de proveedores** para `cmbProveedorDestinatario`: ninguna operación de CU-ABA-05 la entrega. Opciones: usar `ControladorConsultarCatalogoProveedor.seleccionarProveedor()` (está en el diagrama, hoy sin implementar) o una operación del CU de gestión de proveedores.
- `consultarInventario` se inyecta, pero no se usa en este flujo.

**CU-FIN-01**
- Órdenes pendientes = `listarOrdenes()` filtrada a «Concluido» sin comprobante vigente (`obtenerOrdenesFacturadas`). ALT 4.1 aparece al escribir el código de una OT no concluida en `txtCodigoOrdenSeleccionada`. También se rechazan la OT inexistente y la ya facturada.
- Si `seleccionarOrden` acepta la OT, responde `mostrarOrdenesPendientes` con `ordenSeleccionada`, porque la Vista no tiene otra operación para eso. `emitirComprobante` vuelve a validar.
- **Cargos:** servicio = horas × `TARIFA_HORA_MANO_OBRA` (decisión 10). Repuesto = Σ cantidad × `precioUnitario` (decisión 11), solo si la OT tiene repuestos (ALT 6.1). Se calculan con `calcularCargoServicio/calcularCargoRepuesto`, que guardan el monto en `self.cargo`.
- `cedulaCliente` del comprobante = `Vehiculo.cedulaPropietario`. La emisión queda en la auditoría (RNF-SEC-03).
- `OutBoundFacturacionElectronica` e `InBoundFacturacionElectronica` son fronteras locales sin red (decisión 2) y no se llaman en este flujo. `procesarAutorizacion` sigue en `NotImplementedError` (fase 8). Los colaboradores `consultarHistorialVehiculo`, `gestionarClientes` y `notificacionesServicio` se inyectan, pero no se usan.
- `generarPdf` exige `emitir_factura`. ❗ (fase 8) Que el Cliente vea **sus** comprobantes (RNF-SEC-02) necesita ligar `Usuario` con `Cliente`, y eso no está dibujado (ver decisión 14).

**Diferencias con `docs/secuencias.md`** (el orden de las llamadas dibujadas se respeta en los cuatro CU; estas son las llamadas que se agregan):
- INV: `validarRol` al inicio, EX 2.1 antes del paso 3, `auditoria.registrarAccion` en EX 3.1 y al final, y el LED por `activarIndicadorLed.tiraLed`.
- SER: `validarRol`, `validarDatosOrden`, `generarCodigoOrden`, `consultarUltimoKilometraje` y `asignarMecanico.asignarMecanicoDisponible` después del «create».
- ABA: `validarRol`, `validarCantidad`, `sumarCantidad` (ALT 3.2) y `obtenerCatalogo`; `emitir` asigna el código.
- FIN: `validarRol`, `obtenerOrdenesFacturadas`, `generarCargoRepuesto` (ALT 6.1, decisión 4) y `auditoria.registrarAccion`.

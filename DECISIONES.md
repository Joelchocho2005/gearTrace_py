# Registro de decisiones y desviaciones

Historial de lo que se decidió en cada fase cuando el diseño no alcanzaba o se contradecía. El código cita este archivo como «DECISIONES.md, decisión N» (la lista numerada de abajo) o «DECISIONES.md, fase N». Lo que **todavía falta** corregir está en [`PENDIENTES.md`](PENDIENTES.md); varias marcas ❗ de este historial ya se resolvieron el 2026-12-16 (ver la última sección).

# Inconsistencias y datos faltantes (detectados al armar el paquete, 2026-12-09)

Se usó la **decisión por defecto** de cada punto salvo que el grupo dijera otra cosa.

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
- ✅ (resuelto en la fase 4) **Lista de proveedores** para `cmbProveedorDestinatario`: la entrega `ControladorConsultarCatalogoProveedor.seleccionarProveedor()` (ver fase 4).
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

## Fase 4 (2026-12-10): vistas y GUI de los 4 casos de uso
Decisiones aprobadas por el grupo: lista de proveedores con `seleccionarProveedor()`, la tabla de FIN solo con órdenes «Concluido» y la configuración de cajas y LED solo para Gerente y Bodeguero.

**Arquitectura del front**
- **Vista → API → Vista (CLAUDE.md §6):** cada `on...Click()` lee sus atributos, llama a la API por httpx (`nucleo_web/cliente_api.py`) y, según el campo `"vista"` de la respuesta, ejecuta su `mostrar...()`. Este renderiza un bloque de `templates/<mod>/VistaX.html` con `hx-swap-oob`. Los formularios usan `hx-swap="none"`: cada `mostrar...()` decide qué zonas de la pantalla cambia, y lo que el usuario escribió no se toca (por eso EX 7.1 no pierde datos).
- **Parámetro `datos` en las Vistas (regla 4):** las operaciones `mostrar...()` sin parámetros en el diagrama reciben `datos`, que es la respuesta de la API como modelo Pydantic (`RespuestaApi`). `mostrarSesionCerrada(datos=None)` lo recibe opcional.
- **Datos del formulario que no son atributos del diagrama:** se pasan en `datos` (`DatosFormulario`) y nunca como atributo nuevo de la Vista:
  - `onConfirmarOrdenClick(datos)` recibe `confirmarKilometraje`, la segunda pulsación de ALT 7.2;
  - `onAgregarArticuloClick(datos)` y `onConfirmarEmitirPedidoClick(datos)` reciben `codigoPedido`, el pedido en construcción, que viaja en un campo oculto.
- **Infraestructura del front** (no son clases del diagrama):
  - `geartrace_web/nucleo_web/`: configuración, cliente de la API, sesión del navegador, plantillas, menú por rol, rutas comunes y `crear_app(modulos)`.
  - Un `rutas.py` por módulo, que solo lee el formulario y llama a la Vista.
- **Carga inicial de pantallas:**
  - La lista de proveedores de ABA y la tabla inicial de FIN se piden en la ruta de la página.
  - FIN llama a la misma API que `onSolicitarOrdenesPendientesClick()`.
  - ❗ Ninguna Vista tiene una operación «al abrir la pantalla». Si el grupo la quiere, hay que agregarla al diagrama.
- **Sesión:**
  - Token en la cookie `gt_token` (httpOnly, SameSite=Lax, `Secure` con `GEARTRACE_ENTORNO=produccion`).
  - Usuario, rol y permisos en `gt_usuario` (httpOnly), solo para armar el menú. Si alguien altera esa cookie verá opciones de más, pero la API rechaza la operación, porque `validarRol` sigue mandando.
  - Un 401 de la API devuelve al inicio de sesión.
- **Menú por rol (REQ-IU-03):**
  - Las 4 pantallas implementadas se muestran según el permiso que exige su Controlador.
  - Las demás opciones se muestran por rol y abren una página «en construcción». ✅ Es solo una maqueta del menú: el grupo implementa únicamente sus 4 casos de uso, así que esa asignación de roles es provisional y no se va a completar. Está en `nucleo_web/menu.py`.
  - Las opciones del Cliente (citas, avance, notificaciones, reclamos) solo aparecen en la PWA.
  - Si la URL es de un módulo que la app no monta, responde 404. Si el rol no puede usar la pantalla, responde 403.
- **Configuración de cajas e indicadores LED** (`VistaConfigurarIndicadorLed`, `VistaApagarIndicadorLed`, `VistaGestionarUbicacionesAlmacen`): solo para Gerente y Bodeguero. ❗ `ControladorApagarIndicadorLed` no tiene `validarRol` en el diagrama: hoy la API solo exige sesión iniciada para confirmar el retiro. Si el grupo quiere que la API también lo restrinja, hay que agregar `validarRol` a esa clase en el draw.io. ✅ Ubicación confirmada: `ControladorApagarIndicadorLed` está en el paquete INV (API), porque depende de `IndicadorLED` (Supabase) y de `OutBoundTiraLed`; la Raspberry solo tiene el «Controlador de Tira LED» (`geartrace_led.py`), que recibe la orden `apagar` por `POST /led` y apaga el GPIO.

**Cambios en la API**
- **`ControladorConsultarCatalogoProveedor.seleccionarProveedor(datos, sesion)`:** estaba en `NotImplementedError` y ahora lo usa la GUI con `GET /aba/proveedores`. Devuelve los proveedores activos y, si llega `cmbProveedor`, también su catálogo. ❗ Exige el permiso `crear_pedido_reposicion` hasta que la fase 8 defina el de consultar catálogos.
- **`GET /inv/led/estado`:** infraestructura (`inv/estado_led.py`) para la barra superior de INV. Consulta `GET /salud` del servicio LED con un tope de 2 s y no pasa por `OutBoundTiraLed`, porque no enciende ni apaga nada.
- **Respuesta de `localizarArticulo`:** ahora incluye `indiceLed` y `colorHex`, para el «Indicador de posición LED» de `pantallas.md`. En pantalla la posición se muestra como `indiceLed + 1` (posición 1 a 5).

**Dependencias nuevas**
- **`python-multipart`** (0.0.x) en `geartrace_web`: FastAPI la exige para leer formularios (`Form`). No está en el DDS.
- **Fuentes Inter y JetBrains Mono** (OFL), servidas desde `static/fonts/` (las de `@fontsource` 5.3.1, subconjunto latino). Así el escritorio funciona sin Internet.
- **HTMX 2.0.11**, local en `static/js/`.
- **pywebview 6.2** y **PyInstaller 6** en `geartrace_escritorio/requirements.txt`.

**Despliegue (se verifica en la fase 7)**
- **`geartrace_web`:** proyecto de Vercel con Root Directory `geartrace_web`. Vercel detecta FastAPI en `app.py` con la variable `app`; `.python-version` = 3.13; dependencias en `requirements.txt`; los estáticos de `StaticFiles` los sirve la CDN.
- **`geartrace_movil`:** segundo proyecto de Vercel sobre el mismo repositorio, con Root Directory = **raíz del repositorio**. Así el paquete incluye `geartrace_web/`, donde viven las Vistas, sin copiarlas.
  - `pyproject.toml` de la raíz: `[tool.vercel] entrypoint = "geartrace_movil.app:app"`, Python 3.13 y las dependencias.
  - `.vercelignore` deja fuera la API, la Raspberry, la documentación y las pruebas.
  - Se eligió así porque la documentación de Vercel no garantiza que una función Python con su propia carpeta raíz pueda incluir archivos de una carpeta hermana.
  - ❗ El `pyproject.toml` de la raíz solo sirve para Vercel. Si alguien usa `uv run` en la raíz, uv lo tomará como proyecto; en desarrollo se sigue con `.venv` y `requirements-dev.txt`.
- **`geartrace_escritorio`:**
  - El `.spec` genera `dist/geartrace_escritorio.exe`. ❗ Hay que construirlo **en Windows**; desde Linux no se puede.
  - La URL de la API se toma de `API_URL` o del archivo `geartrace_escritorio.env` junto al `.exe`.
  - Probado en el PC (Linux) que el servidor local arranca y sirve FIN y SEG. Falta probar la ventana de pywebview en Windows, junto con la descarga del PDF (`ALLOW_DOWNLOADS`).
- **PWA:**
  - `sw.js` solo cachea `/static/` y `/pwa/`; las páginas y los datos van siempre a la red.
  - Los iconos (192, 512 y *maskable* 512) son el logo de la barra lateral: un cuadro naranja sobre el fondo base.
  - En localhost (HTTP) se puede instalar desde Chrome. En el celular necesita HTTPS, que da Vercel.

**Pruebas (`tests/gui/`, Playwright + Chromium)**
- **Entorno:** la API y los tres fronts se levantan con Uvicorn en hilos, sobre SQLite (archivo temporal) con los datos de demostración y un doble de la tira LED.
- **Cobertura:** una prueba por estado (26), que guarda su captura en `tests/gui/capturas/` con el nombre del PNG de Penpot. Además:
  - una prueba de menú y acceso por cada rol;
  - una de contraseña errónea, una sin sesión, una de cookies httpOnly y una de cierre de sesión;
  - una de la PWA y una del escritorio;
  - 7 de 320 px sin scroll horizontal (incluido el menú desplegable);
  - `tests/test_paleta.py`, que vigila que solo se usen los colores de la paleta.
- **Estados con fallas simuladas:** EX 4.1 (LED caído), EX 7.1 (`guardar` falla) y EX 4.1 de SER (sin mecánicos) se reproducen cambiando el doble de la tira o la base de prueba. A mano:
  - EX 4.1 de INV: apagar el servicio LED;
  - EX 4.1 de SER: `UPDATE ser.mecanico SET disponible = false`;
  - EX 7.1 de ABA: detener PostgreSQL justo antes de «Confirmar y emitir pedido».
- **Requisito:** `python -m playwright install chromium`, una sola vez.

**Diferencias visuales con los PNG de Penpot** (las capturas están en `tests/gui/capturas/`, con el mismo nombre)
1. **Fila seleccionada e ítem activo del menú:** en Penpot tienen un fondo marrón translúcido, que no está en la paleta. Se usa el fondo base `#020617` con la barra naranja de 3 px.
2. **Barra lateral:**
   - Penpot muestra solo el módulo de la pantalla abierta. Aquí también, y los demás módulos permitidos al rol aparecen bajo «Otros módulos».
   - Al pie de la barra van «Sesión: usuario» (`lblUsuarioActual`) y «Cerrar sesión», que en Penpot no aparecen.
   - Ancho de 240 px, como en los marcos de SER, ABA y FIN; el estándar dice 256 y el marco de INV también.
3. **Barra superior de INV:** Penpot no la tiene. Se agregó con «Raspberry conectada» o «sin conexión» y el rol, porque lo pide la fase. El estado se marca con un punto naranja o hueco más el texto, sin verde ni rojo.
4. **Formatos de código y fecha:** los ejemplos de Penpot (`OT-000318`, `FI-000127`, `PED-2026-031`, `ART-0112`) son de relleno. La app muestra los reales:
   - órdenes `OT-2026-NNN`;
   - comprobantes `FAC-2026-NNN`;
   - pedidos `PED-2026-NNN`;
   - artículos de la demo, como `FRN-001`.
   Los montos van como `$1 234,50`, igual que en Penpot.
5. **Textos de los mensajes:** se usan los de la API (ERS), no los de relleno de Penpot. Por ejemplo, EX 3.1 dice «El artículo «X» no existe o no está registrado.» y ALT 3.2 dice «Inventario crítico: …».
6. **Ubicación en INV:** se muestra «Estante A, caja CAJA-A», con el código de la caja en la demo, y debajo un indicador de 5 posiciones con la encendida en naranja (componente «Indicador de posición LED» del estándar). Penpot solo tiene el texto.
7. **EX 4.1 de SER (sin mecánicos):** Penpot muestra los datos del vehículo. La API solo devuelve el aviso, así que los datos no aparecen.
8. **Tabla de FIN:**
   - La columna «Cliente» muestra la cédula, porque la API no da el nombre.
   - «Concluida» pasa a ser «Ingreso», porque la OT no guarda la fecha de conclusión.
   - Solo aparecen órdenes «Concluido» (decisión del grupo). ALT 4.1 se reproduce escribiendo el código de una OT no concluida (`OT-2026-003`) en «Código de la orden».
   - La tabla de cargos no tiene la columna «Detalle», porque el detalle va dentro del concepto que arma la API.
9. **Resumen de ABA:** el total queda alineado a la izquierda, junto al botón «Descargar PDF» (el diseño no tiene PDF).
10. **Radios:** controles de 8 px, como en Penpot. El estándar dice 12 px.

## Fase 5 (2026-12-10): tira LED, apagado automático y Alexa
Resueltas con la decisión por defecto.

**Interfaz con la tira LED**
- **DataTypes** `SolicitudLed` y `RespuestaLed`: clases Pydantic en `geartrace_api/geartrace/inv/Vista/`, un archivo cada una. Van en Vista porque son el mensaje de la frontera `OutBoundTiraLed`, no entidades ni lógica. `geartrace_led.py` (otro artefacto, la Raspberry no tiene el código de la API) lleva una copia con los mismos campos; `tests/led/test_contrato_led.py` compara los esquemas.
- **Decisión 1 aplicada:** `enviarEncendidoLed(indice, color)` y `enviarApagadoLed(indice)` conservan la firma del diagrama; por dentro arman `SolicitudLed` y devuelven `RespuestaLed`. Nunca lanzan: error, rechazo (401/400) o tiempo agotado → `RespuestaLed(confirmado=False)`. Actualizan `indiceLed`, `colorHex` y `estadoEncendido` solo si la Raspberry confirma.
- **Tiempo (RNF-DIS-01):** la llamada al LED dura como máximo `LED_TIEMPO_ESPERA_SEG` − 0,2 s (conexión y lectura en conjunto), para que la **búsqueda completa** no pase de 2 s. Medido en el PC con el servicio LED colgado: 1,81 s con aviso. La espera en un hilo del controlador queda como respaldo con el mismo tope.
- La API manda la cabecera `ngrok-skip-browser-warning` para que el plan gratis de ngrok no devuelva su página de aviso.
- **Servicio LED:** `led_local.db` con la biblioteca estándar `sqlite3` (sin dependencias nuevas en la Raspberry). Tablas `estado_led` (una fila por posición), `comando_led` (bitácora de cada orden, confirmada o no) y `configuracion` (número de LED, GPIO, brillo, simulado). Brillo por defecto 64/255 (`LED_BRILLO`). Sin `LED_CLAVE` configurada rechaza todo con 401. `GET /salud` queda abierto para `iniciar_ngrok.sh` y el vigía. Los errores de validación responden 400 (no el 422 de FastAPI), como pide la interfaz.
- Variables nuevas: `LED_BRILLO`, `LED_BD`, `ALEXA_VERIFICAR_FIRMA`, `PLANIFICADOR_ACTIVO`. El lanzador genera `LED_CLAVE` si está vacía.

**Apagado (decisión 16: `tiempoLimite` en segundos)**
- `IndicadorLED.encendido` pasa a True cuando la Raspberry confirma el encendido en CU-INV-07 (antes no se tocaba).
- ❗ **Hora de encendido:** `IndicadorLED` no tiene ese atributo y no se inventa. El Planificador cuenta el plazo desde que **ve** el LED encendido (revisa cada 2 s). Consecuencias: si la API se reinicia, el plazo vuelve a empezar; si se localiza de nuevo la misma caja antes de que venza, el plazo no se reinicia. Si el grupo quiere precisión, hay que agregar un atributo (p. ej. `fechaEncendido`) al diagrama.
- Si el apagado no se confirma (servicio LED caído), el indicador sigue «encendido» y el Planificador reintenta cada 10 s.
- **Firmas** (convención de la fase 3, `sesion` al final): `apagarIndicador(indiceLed, sesion)`, `procesarTiempoCumplido(indiceLed, sesion)`, `confirmarRetiro(datos, sesion)` con `EntradaConfirmarRetiro(indiceLed)`, `InBoundTemporizadorLed.recibirEventoTiempoCumplido(indice, sesion)` e `InBoundInterpreteVoz.recibirComandoVoz(comando, sesion)`.
- `confirmarRetiro` tiene ruta (`POST /inv/indicadores/{indiceLed}/confirmar-retiro`) y solo exige sesión iniciada: `ControladorApagarIndicadorLed` no tiene `validarRol` en el diagrama. ✅ (fase 4) La ven solo Gerente y Bodeguero (decisión del grupo).
- **Planificador de Agentes Tiempo** (`planificador_agentes_tiempo/planificador.py`, infraestructura): tareas asyncio en el `lifespan` de la API, con el trabajo de base en un hilo. `verificacion_stock` y `verificacion_entregas` están declaradas pero desactivadas hasta la fase 8 (sus controladores siguen en `NotImplementedError`).
- Las fronteras InBound no tienen en el diagrama un atributo hacia su controlador: se arman con `inv/ensamblado.py` (infraestructura), que también usan las rutas de INV.

**Alexa (decisión 17: el comando es el texto del slot)**
- `POST /alexa` con `ask-sdk-core` y `ask-sdk-webservice-support`: verifica firma, hora (< 150 s) y `ALEXA_SKILL_ID` (si está definido). Una petición inválida → 400 sin tocar el inventario. `ALEXA_VERIFICAR_FIRMA=0` solo en pruebas.
- La ruta recibe la sesión de BD por la dependencia de FastAPI, igual que las demás.
- Manejadores: bienvenida, `LocalizarArticuloIntent` (slot `pieza`, `AMAZON.SearchQuery`), `FallbackIntent` y slot vacío → pide repetir (CU-EXT-01 EX 2.1), ayuda, salir y un manejador de errores que responde con un mensaje hablado. Tras localizar, la sesión de Alexa se cierra.
- Invocación **«gear trace»** (es-US). Modelo en `geartrace_api/alexa/modelo-interaccion.json`; pasos fuera del código en `ALEXA.md`.
- La voz no valida rol (fase 3): Amazon autentica por la firma y la skill solo funciona en la cuenta del taller (modo desarrollo).

**Diferencias con `docs/secuencias.md`** (CU-INV-07 por voz): ninguna invertida ni omitida. Se agregan la verificación de la petición en `/alexa`, la auditoría y el cambio de `IndicadorLED.encendido`.

**Mediciones en el PC** (API + PostgreSQL local + servicio LED simulado por HTTP):
- RNF-PER-01, 50 búsquedas con LED: mediana ≈ 15 ms, p95 ≈ 21 ms (prueba `test_rnf_per_01_50_busquedas_percentil_95`, imprime los valores).
- RNF-DIS-01, servicio LED colgado: 1,81 s con aviso. Con el servicio apagado (conexión rechazada): inmediato.
- Apagado automático: encendido a las 09:26:27, apagado a las 09:26:58 (`tiempoLimite` = 30 s).

**Falta probar en la Raspberry real** (no se puede desde el PC)
- `rpi_ws281x` con la tira física: orden de colores (algunas WS2812B son GRB), GPIO 18 con PWM y que el brillo 64 se vea bien.
- Que el servicio corra como root con systemd y cree `led_local.db` en su carpeta (fase 7).
- Latencia real Railway → ngrok → Raspberry (debe caber en 1,8 s) y que la red del laboratorio permita la salida de ngrok.
- La skill con un Echo real (y el tiempo de la respuesta hablada, RNF-PER-02 ≤ 3 s).

## Fase 6 (2026-12-10): pruebas, RNF y trazabilidad
- **Comando único:** `herramientas/pruebas.sh` (Bash, sin `make`, para no depender de él). Levanta el PostgreSQL local si `DATABASE_URL_PRUEBAS` apunta a 127.0.0.1, corre `pytest` con cobertura, hace la carga de RNF-PER-04 con la API y el LED simulado en procesos aparte y regenera `informes/`. Al salir apaga lo que levantó. ❗ En Windows hay que correrlo desde Git Bash o WSL.
- **`pytest-cov` 7.1** agregado a `requirements-dev.txt`. Cobertura total: 92 %. Los controladores de los 4 CU quedan entre 93 % y 98 %; lo no cubierto son, sobre todo, operaciones que siguen en `NotImplementedError` (no son de los 4 CU).
- **Huecos de flujo completados:**
  - ALT 2.1 de SER en la GUI: el aviso ahora ofrece «Registrar vehículo» (enlace a la pantalla, que está en construcción) sin perder la sesión, como pide la ERS. Usa el `permiteRegistrarVehiculo` que la API ya devolvía.
  - Pruebas de robustez (`tests/api/test_robustez_cu.py`): falla de BD en SER y FIN, artículo sin caja, caja sin indicador y OT ya facturada.
- **Matriz de trazabilidad:**
  - Se genera leyendo `tests/` con `ast` y la convención de nombres que ya seguían las pruebas (`cu_inv_07_alt_3_2`, `test_gui_<cu>.py`); no hacen falta marcas nuevas.
  - Las clases de cada CU salen de `docs/secuencias.md`.
  - ❗ `docs/casos-de-uso.md` solo da los RF de cada CU, no de cada paso. El reparto de RF por flujo de la matriz es una propuesta (en `CASOS` de `herramientas/matriz_trazabilidad.py`); el grupo debe confirmarlo con la ERS.
- **RNF-PER-04:**
  - «Consultas de catálogo» = catálogo de proveedor y localizar artículo; «emisiones» = emitir pedido de reposición. Las facturas no sirven para carga repetida: cada OT concluida se factura una sola vez.
  - El valor válido es el de `herramientas/carga_rnf_per_04.py` contra la API en su propio proceso con PostgreSQL. La prueba de humo dentro de pytest (SQLite, la carga y la API en el mismo proceso) solo verifica 0 errores; sus tiempos no cuentan, por el GIL de Python.
  - El informe guarda la corrida de 1 minuto; la de 10 minutos se lanza con `herramientas/pruebas.sh --minutos 10`.
- **RNF-SEC-02:** las 8 operaciones de FIN son sus 8 Vistas y Controladores. Están implementadas Emitir factura interna y los dos cargos que genera: 18 casos verificados. Las otras 5 (30 casos) cuentan como pendientes (`skip`), y también «el Cliente solo ve lo suyo», que depende de Consultar comprobantes.
- **RNF-SEC-03:** se verifican 20 emisiones; pagos y anulaciones quedan pendientes (sus controladores no existen). Por eso el estado es «cumple en lo implementado».
- **RNF no medibles en local** (PER-02, PER-03, DIS-02, STO-01, SEC-01): aparecen en `informes/rnf.md` con el motivo y la fase donde se verifican.
- **Playwright y asyncio:** la sesión de Playwright deja un bucle de asyncio abierto en el hilo principal, así que la prueba de humo corre la carga en un hilo propio.
- **Recorrido con el entorno levantado** (lanzador: PostgreSQL local, API, web, PWA, LED simulado y front del escritorio), 24 pasos de los 4 CU en Chromium. Encontró un error y se corrigió:
  - **ABA, clics rápidos en «Agregar al pedido»:** la respuesta de cada línea redibujaba el combo del artículo. Si el usuario ya había elegido el artículo siguiente, la elección volvía al anterior y la cantidad se sumaba a otra línea. Con la red lenta de Railway era probable que pasara. Ahora `mostrarCatalogo()` solo redibuja el combo al elegir proveedor (cuando `cmbArticuloCatalogo` está vacío), y todos los botones de acción de las 4 pantallas quedan deshabilitados mientras su petición está en curso (`hx-disabled-elt`), lo que también evita los envíos dobles. Prueba nueva: `test_aba_clics_rapidos_no_cambian_el_articulo`.

## Montaje final sin nube y menú de los 4 CU (2026-12-10)
> **Superado el 2026-12-16** en lo que toca al despliegue (se vuelve a Railway, Supabase, Vercel y ngrok en la Raspberry). El menú de los 4 CU sigue vigente.

Decisión del grupo: el sistema no se despliega en la nube. Corre en el PC del taller, con la Raspberry Pi para la tira y un Echo para la voz. Guía: `PRUEBA-LOCAL.md`.
- ❗ **Cambia `CLAUDE.md` §3-4** (Railway, Vercel y Supabase): el grupo debe actualizarlo junto con el diagrama de despliegue (fila 6 de «Cambios en documentos-diagramas»). El código no cambió de forma: Railway, Vercel y Supabase siguen siendo posibles solo con el `.env`.
- **Red:**
  - La API llama a la Raspberry por la red local (`LED_URL=http://<IP>:8100`, con `X-Clave-Led`).
  - La Raspberry ya no usa ngrok: el túnel lo abre el lanzador en el PC, hacia la API, porque Alexa es lo único que necesita una URL HTTPS pública.
  - ❗ Si la red del laboratorio aísla a los equipos entre sí, se usa el hotspot del celular o un cable de red.
- **Lanzador:**
  - Detecta si `LED_URL` es local (levanta el LED simulado) o la Raspberry (solo comprueba que responda).
  - Abre ngrok si `NGROK_DOMINIO` tiene valor.
  - `--reiniciar-demo` borra la base local (y solo la local) y la vuelve a crear con los datos de demostración.
- **Raspberry:**
  - `raspberry/instalar.sh` instala `geartrace_led.py` en `/opt/geartrace_led` con su `.venv`, `.env` (clave generada) y `geartrace-led.service` (root, `LED_HOST=0.0.0.0`).
  - `geartrace_led.py` se puede arrancar directamente (`python geartrace_led.py`, con `LED_HOST` y `LED_PUERTO`).
  - Los scripts de ngrok y el vigía del túnel en la Raspberry ya no hacen falta.
- **Menú:**
  - Solo las 4 pantallas, según el permiso de la API.
  - Se quitaron la página «en construcción» y su ruta genérica. Una dirección de otra pantalla responde 404.
  - El Contador ve sus pantallas en la app de escritorio. Cliente y Proveedor no tienen pantallas en esta versión.
  - La PWA queda solo con inicio y cierre de sesión.
- **ALT 2.1 de SER:** se quitó el enlace a «Registrar vehículo», porque esa pantalla no se implementa. El aviso dice que el vehículo no está registrado y que hay que registrarlo para crear la orden.
- **Probado en el PC** con la Raspberry simulada en la red local (`geartrace_led.py` en 192.168.3.96:8100): el lanzador la detecta, la búsqueda enciende el LED por la red en 0,15 s y el planificador lo apaga a los 31 s. `/alexa` sin firma → 400.
- **Falta probar:** la tira real, el túnel de ngrok con tu dominio y la skill con el Echo.


## Los 4 CU en la web del taller (2026-12-12)
El diagrama de componentes nuevo (pestaña «Componentes y Despliegue» de `Despliegue.xml`) pone las Vistas de los 6 módulos dentro de `geartrace_web`. La app móvil y la de tablet (React Native) de «Despliegue hecho en clases» son solo de diseño: no se implementan.
- `MODULOS_TALLER` ahora incluye `fin`: el Contador y el Gerente emiten la factura interna desde la web (`/fin/emitir-factura-interna`). Al iniciar sesión, el Contador entra directo a esa pantalla.
- `geartrace_escritorio/` y `geartrace_movil/` se conservan (no estorban), pero ya no son necesarios para la demostración y no están en el diagrama nuevo. ❗ El grupo decide si se borran.
- Pruebas: `test_gui_fin_01.py` corre ahora contra la web del taller; el menú por rol incluye FIN y se agregó 320 px para FIN en la web.
- ❗ **Railway y Supabase:** el diagrama «Despliegue hecho en clases» los dibuja, pero el montaje vigente (2026-12-10) es local. Queda por decidir con el grupo; el código ya funciona con ambos cambiando solo el `.env`.
- ❗ `docs/` y `CLAUDE.md` §3-5 todavía describen el escritorio del contador y la PWA; el grupo debe actualizarlos.


## Auditoría y despliegue en la nube, solo web (2026-12-16)
Auditoría de conformidad contra el diagrama de componentes y despliegue, y preparación del despliegue. Pasos completos en `DESPLIEGUE.md`.

**Decisiones**
- **Nube otra vez (decisión del grupo):** API en Railway, base en Supabase, web en Vercel y túnel de ngrok en la Raspberry hacia el servicio LED. Queda así lo que ya decía `CLAUDE.md` §3-4; se descartan el montaje local y el túnel de ngrok del PC hacia la API.
- **Solo web.** La web del taller es el único cliente de la API.
  - Se borraron `geartrace_movil/` (PWA), `geartrace_escritorio/` (pywebview), `pyproject.toml` y `.vercelignore` de la raíz (solo servían a la PWA en Vercel), y `herramientas/construir_exe.bat`.
  - Se quitó el modo PWA de `geartrace_web`: el parámetro `pwa`, el manifiesto en `base.html` y el registro del service worker.
  - Las apps móvil y tablet (React Native) del diagrama «Despliegue hecho en clases» son solo de diseño. Además, `CLAUDE.md` §3 prohíbe React.
  - ❗ El grupo debe quitar del diagrama los nodos móvil, tablet, PWA y escritorio, o marcarlos como «no implementado».
- **Interfaces `IInventario`, `ISeguridad`... sin clase en el código.** Siguen siendo nombres del diagrama de componentes, como antes. Crearlas como `Protocol` serían clases nuevas fuera de `docs/clases.json`. Las dependencias entre módulos siguen la regla 8 y `tests/test_dependencias.py` las vigila.
  - ❗ Si el ingeniero las exige como clases, hay que agregarlas primero al diagrama.
- **Voz:** solo existe `LocalizarArticuloIntent`, que ya enciende el LED de la caja.
  - ❗ Una orden aparte «enciende la caja N» necesita una operación nueva en el diagrama. No se agregó.
- **Alexa sin vinculación de cuentas:** Amazon firma cada petición y la API la verifica (`ALEXA_VERIFICAR_FIRMA=1`, `ALEXA_SKILL_ID`). La skill sigue en modo desarrollo.

**Correcciones**
- **Núcleo Común sin dependencias de módulos.** `usuario_actual` pasó de `nucleo_comun/autenticacion.py` a `seg/sesion_actual.py`; antes importaba `seg.Modelo.Sesion` y `Usuario`, un ciclo oculto seg → núcleo → seg. El Núcleo Común conserva `crear_token`, `leer_token`, `token_actual` y `no_autorizado`, y solo requiere IBaseDatos. Las rutas de los 5 módulos importan `usuario_actual` desde `seg`; el diagrama ya dice que todos requieren ISeguridad.
- **Railway:**
  - `geartrace_api/.python-version` (3.13);
  - `railway.toml`: Railpack; `alembic upgrade head` antes de desplegar; arranque `uvicorn main:app --host 0.0.0.0 --port $PORT`; chequeo `/salud`; una réplica porque el Planificador vive en el proceso;
  - `railpack.json`: Pango, HarfBuzz y DejaVu para WeasyPrint.
  - CORS no hace falta: el navegador solo habla con Vercel, y Vercel llama a la API desde el servidor.
- **Supabase:** migración `0005_rls_en_todas_las_tablas` activa RLS sin políticas en las 35 tablas. `anon` y `authenticated` no ven nada; la API entra como dueña de las tablas. Prueba nueva: `test_rls_activo_en_todas_las_tablas` (postgres).
- **Contraseñas de demostración:** con `GEARTRACE_ENTORNO=produccion`, `datos_demo.py` ya no crea usuarios con las contraseñas del repositorio. Usa `CLAVE_INICIAL_<USUARIO>` o una aleatoria, y las muestra una vez. En desarrollo no cambia nada. Prueba nueva: `test_datos_demo_en_produccion_no_usan_contrasenas_publicas`.
- **Raspberry:**
  - Vuelven `geartrace-ngrok.service`, `geartrace-ngrok-vigia.service`/`.timer` (cada 2 min), `iniciar_ngrok.sh`, `vigilar_ngrok.sh` y `ngrok.yml.ejemplo`.
  - `LED_HOST=127.0.0.1`: el servicio ya no queda abierto en la red local.
  - `instalar.sh` comprueba Python 3.13 (Raspberry Pi OS Trixie, o uv), apaga el audio analógico (comparte el PWM con el GPIO 18), instala ngrok desde su repositorio oficial con el authtoken y habilita los 3 servicios.
- **Respaldo (RNF-STO-01):** `.github/workflows/respaldo.yml`, con `pg_dump` 17 de los 6 esquemas a las 03:00 de Ecuador y artefacto de 7 días. Secreto `SUPABASE_DB_URL`.
- **Limpieza:**
  - Se borró la carpeta vacía `geartrace_api/geartrace/inv ser aba fin cli seg/`, resto de una creación de carpetas que falló.
  - El lanzador de desarrollo ya no abre ngrok ni la PWA.
  - `ALEXA.md` y `PRUEBA-LOCAL.md` quedan reemplazados por `DESPLIEGUE.md`.
  - `.env.ejemplo`, `README.md`, `CLAUDE.md` y el informe de RNF no locales quedan alineados con la nube.

**Queda pendiente (no se puede hacer desde el código)**
- Ejecutar `DESPLIEGUE.md`: crear los proyectos, cargar las variables y conectar la Raspberry.
- Medir en producción:
  - la latencia Railway → ngrok → Raspberry, que debe caber en los 2 s de RNF-PER-01;
  - la respuesta de voz en ≤ 3 s (RNF-PER-02);
  - que la red del laboratorio deje salir el túnel de ngrok (punto 21).
- `ControladorApagarIndicadorLed` sin `validarRol` (fila 1 de «Cambios en documentos-diagramas») y el Planificador con stock y entregas apagados siguen igual.
- ❗ `docs/` (no se edita) aún describe la PWA y el escritorio.

## Pendientes aplicados (2026-12-16)
De los 20 pendientes de la auditoría se resolvieron en el código los siguientes; lo que queda (diagramas, documentos y tareas fuera del código) está en `PENDIENTES.md`.
- **Permisos (seg/permisos.py):** el Gerente tiene todos; nuevos `apagar_indicador_led` (Gerente, Bodeguero), `consultar_catalogo_proveedor` (Gerente, Bodeguero) y `consultar_comprobantes` (Gerente, Contador, Cliente). `datos_demo.py` los agrega solo en una base existente.
- **Apagado del LED:** `ControladorApagarIndicadorLed` recibe `validarRol` y `confirmarRetiro` exige `apagar_indicador_led` (un Mecánico recibe 403).
- **`IndicadorLED.fechaEncendido`** (migración `0006`): se guarda al encender y se borra al apagar. El Planificador cuenta `tiempoLimite` desde esa fecha, así un reinicio de la API ya no alarga el encendido; si falta, cuenta desde que lo ve.
- **PDF del pedido:** `ControladorCrearPedidoReposicion.generarPdf(pedido, datos, sesion)` reemplaza a `aba/documento_pdf.py` y valida `crear_pedido_reposicion`.
- **Borradores abandonados:** el borrador guarda `fechaEmision` al crearse (la emisión la sobrescribe); al crear un borrador nuevo se borran los de más de 24 h (`HORAS_BORRADOR_ABANDONADO`).
- **El Cliente solo ve sus comprobantes (RNF-SEC-02):** `ControladorConsultarComprobantes.consultarComprobantes(datos, sesion)` y `obtenerComprobante(numero, datos, sesion)`; API `GET /fin/comprobantes` y `GET /fin/comprobantes/{numero}`; pantalla `VistaConsultarComprobantes` en la web (menú de Gerente, Contador y Cliente). El Cliente se reconoce porque el correo de su Usuario es el de su Cliente; en la demo el Usuario `cliente` tiene el correo de María Fernanda Ortiz.
- **Agentes Tiempo diarios activos:** `ControladorEmitirAlertaStockBajo` (artículos con stock ≤ mínimo) y `ControladorNotificarRetrasoEntrega` (pedidos «Generado» con la entrega estimada vencida). Los OutBound dejan la alerta en el registro `geartrace.alertas` (Deploy Logs de Railway), porque las alertas son solo dentro de la app y todavía no hay pantalla para ellas.
- **`herramientas/medir_produccion.py`:** mide `/salud`, el inicio de sesión y Localizar con LED contra la API real y guarda `informes/datos/RNF-PER-01-produccion.json`.
- **Voz:** `skill.py` usa `get_slot` en vez de `get_slot_value`, que el SDK marca como obsoleto.

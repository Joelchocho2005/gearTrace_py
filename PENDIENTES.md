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

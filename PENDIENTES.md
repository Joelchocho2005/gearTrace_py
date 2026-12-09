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

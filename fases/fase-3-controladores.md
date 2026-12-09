# Fase 3 · Controladores y API REST

---

Fase 3 de GearTrace: controladores y API. Lee `CLAUDE.md` (secciones 2, 6 y 8), `docs/secuencias.md`, `docs/casos-de-uso.md` y `PENDIENTES.md`. Muéstrame un plan corto antes de programar.

Objetivo: la lógica de los 4 casos de uso y la seguridad, orquestada por los controladores exactamente como en las secuencias, expuesta como REST.

Tareas
1. **SEG** (dependencia de todo): `ControladorIniciarSesion.iniciarSesion()` (bcrypt + JWT con el rol; guarda `Sesion`), `ControladorCerrarSesion.cerrarSesion()`, `ControladorValidarRol.validarRol(usuario, permiso)` y `verificarPermiso()`, `ControladorAuditoria.registrarAccion(usuario, accion)` y `filtrarAuditoria()`. Una dependencia de FastAPI en `nucleo_comun` que lee el token y entrega el usuario. Tabla de permisos por rol según la ERS 2.4 y RNF-SEC-02 (facturación solo Contador y Gerente).
2. **CU-INV-07**: `ControladorLocalizarArticulo.localizarArticulo()` y `procesarComandoVoz(termino)` siguiendo `docs/secuencias.md` paso a paso, con EX 2.1, EX 3.1 (auditoría de búsqueda fallida), ALT 3.2 y EX 4.1. La llamada a `OutBoundTiraLed.enviarEncendidoLed(indice, color)` se hace a través del atributo `tiraLed` inyectado; en esta fase usa un doble de prueba (la implementación real es de la fase 5). Si el LED falla o tarda más de 2 s, la búsqueda igual devuelve la ubicación con el aviso.
3. **CU-SER-04**: `ControladorRegistrarOrdenTrabajo.buscarPlaca()`, `confirmarOrden()`, `validarDatosOrden()`, `generarCodigoOrden()` (OT-YYYY-NNN), con ALT 2.1, EX 3.1, EX 4.1, ALT 7.1 y ALT 7.2 (la segunda confirmación con el mismo kilometraje continúa). Implementa también lo que usa: `ControladorAsignarMecanico.asignarMecanicoDisponible(codigoOrden)` y `consultarMecanicosDisponibles()`.
4. **CU-ABA-05**: `ControladorCrearPedidoReposicion.seleccionarProveedor()`, `agregarArticulo()`, `validarCantidad(cantidad)`, `confirmarEmitirPedido()` con ALT 3.1, ALT 3.2, EX 5.1 y EX 7.1, y `ControladorConsultarCatalogoProveedor.obtenerCatalogo(proveedor)`. El pedido en construcción se guarda como `PedidoReposicion` sin emitir (estado interno de borrador; anota el nombre del estado en `PENDIENTES.md`) hasta `emitir()` → «Generado». Endpoint que genera el PDF del pedido con WeasyPrint (RNF-COM-01).
5. **CU-FIN-01**: `ControladorEmitirFacturaInterna.solicitarOrdenesPendientes()`, `seleccionarOrden()`, `emitirComprobante()`, `generarPdf(comprobante)`, con ALT 4.1 y ALT 6.1, usando `ControladorConsultarAvanceServicio.listarOrdenes()` y `obtenerAvance(codigoOrden)`, `ControladorGenerarCargoServicio.generarCargoServicio(codigoOrden)` y `ControladorGenerarCargoRepuesto.generarCargoRepuesto(codigoOrden)` (decisiones 10 y 11 de `PENDIENTES.md`). Comprobante FAC-YYYY-NNN en «Pendiente de Cobro». Auditoría de la emisión. `In/OutBoundFacturacionElectronica` según la decisión 2.
6. **Rutas REST** en `<mod>/rutas.py`, una por operación que la Vista invoca. La ruta solo valida el token, arma el controlador e invoca la operación; nada de lógica. Cada respuesta incluye `"vista"` con el nombre de la operación de la Vista a ejecutar (`mostrarMensaje`, `mostrarUbicacionExacta`, `mostrarAlertaOrden`, `mostrarDatosVehiculoYMecanicos`, `mostrarFichaOrdenCreada`, `mostrarCatalogo`, `mostrarAlertaPedido`, `mostrarResumenPedido`, `mostrarOrdenesPendientes`, `mostrarAlertaFacturacion`, `mostrarComprobanteEmitido`) y sus datos. Documenta las rutas en `README.md` (tabla ruta → operación).
7. Pruebas de API en `tests/api/` con el cliente de pruebas de FastAPI: un test por flujo básico, alternativo y excepción de cada CU (nombre del test con el código, por ejemplo `test_cu_inv_07_ex_3_1_no_encontrado`), y pruebas de acceso por rol (RNF-SEC-02: los 6 roles contra emitir factura).

No hagas: pantallas, servicio LED real, Alexa real. No implementes todavía los demás CU (sus métodos siguen con `NotImplementedError`).

Listo cuando
- `pytest -q` pasa y hay al menos un test por cada ALT/EX listado en `docs/casos-de-uso.md` para los 4 CU.
- El orden de llamadas de cada controlador coincide con `docs/secuencias.md` (revisa y dime si hay alguna diferencia).
- Ninguna ruta contiene reglas de negocio.

Al terminar: tabla ruta → operación, decisiones nuevas en `PENDIENTES.md`, commit `fase 3: controladores y API de los 4 casos de uso`.

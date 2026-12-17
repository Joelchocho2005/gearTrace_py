# Nombres iguales a los diagramas

Generado por `tests/test_nombres_diagrama.py` (no editar a mano). Fuente: `docs/clases.json`.
Cada fila es una clase del diagrama: el archivo donde vive y los atributos y operaciones que la
prueba encontró con el nombre exacto. En las operaciones se muestran los parámetros reales; los
únicos extras permitidos, siempre al final, son `datos` (regla 4) y `sesion` (fase 2).

- Clases: **142 de 142** coinciden con el diagrama.
- Atributos encontrados: **478 de 478**.
- Operaciones encontradas con sus parámetros: **243 de 243**.
- Clases de paquetes externos sin duplicar: **20** comprobadas.

## INV

| Clase | Subpaquete | Archivo | Atributos | Operaciones | Resultado |
|---|---|---|---|---|---|
| `VistaGestionarCatalogoArticulos` | Vista | `geartrace_web/inv/Vista/VistaGestionarCatalogoArticulos.py` | `txtCodigoArticulo`, `txtNombreArticulo`, `cmbCategoria`, `txtStockMinimo` | `onGuardarArticuloClick()`, `onEliminarArticuloClick()`, `mostrarCatalogo()` | ✅ |
| `VistaAjustarStockFisico` | Vista | `geartrace_web/inv/Vista/VistaAjustarStockFisico.py` | `txtCodigoArticulo`, `txtCantidadFisica`, `txtMotivoAjuste` | `onConfirmarAjusteClick()`, `mostrarStockActualizado()` | ✅ |
| `VistaGestionarUbicacionesAlmacen` | Vista | `geartrace_web/inv/Vista/VistaGestionarUbicacionesAlmacen.py` | `txtCodigoCaja`, `txtEstante`, `cmbArticuloAsignado` | `onAsignarUbicacionClick()`, `mostrarMapaUbicaciones()` | ✅ |
| `VistaConfigurarIndicadorLed` | Vista | `geartrace_web/inv/Vista/VistaConfigurarIndicadorLed.py` | `cmbCaja`, `txtIndiceLed`, `txtColorHex` | `onGuardarConfiguracionLedClick()`, `onProbarLedClick()` | ✅ |
| `VistaConsultarInventario` | Vista | `geartrace_web/inv/Vista/VistaConsultarInventario.py` | `txtFiltroBusqueda`, `cmbCategoriaFiltro`, `tablaInventario` | `onFiltrarInventarioClick()`, `mostrarListadoInventario()` | ✅ |
| `VistaRegistrarUsoRepuesto` | Vista | `geartrace_web/inv/Vista/VistaRegistrarUsoRepuesto.py` | `txtCodigoArticulo`, `txtCantidadUsada` | `onRegistrarConsumoClick()`, `mostrarConsumoRegistrado()` | ✅ |
| `VistaEmitirAlertaStockBajo` | Vista | `geartrace_web/inv/Vista/VistaEmitirAlertaStockBajo.py` | `tablaArticulosCriticos`, `lblMensajeAlertaStock` | `onVerificarStockMinimoClick()`, `mostrarAlertaStockBajo()` | ✅ |
| `VistaLocalizarArticulo` | Vista | `geartrace_web/inv/Vista/VistaLocalizarArticulo.py` | `txtTerminoBusqueda`, `lblUbicacionCaja`, `lblStockDisponible` | `onLocalizarArticuloClick()`, `mostrarUbicacionExacta(datos)`, `mostrarMensaje(texto)` | ✅ |
| `VistaBuscarArticulo` | Vista | `geartrace_web/inv/Vista/VistaBuscarArticulo.py` | `txtCriterioBusqueda`, `tablaResultadosBusqueda` | `onBuscarArticuloClick()`, `mostrarCoincidencias()`, `mostrarErrorBusqueda()` | ✅ |
| `InBoundInterpreteVoz` | Vista | `geartrace_api/geartrace/inv/Vista/InBoundInterpreteVoz.py` | `comandoVozRecibido`, `terminoPiezaExtraido` | `recibirComandoVoz(comando, sesion)` | ✅ |
| `InBoundTemporizadorLed` | Vista | `geartrace_api/geartrace/inv/Vista/InBoundTemporizadorLed.py` | `indiceLedExpirado`, `tiempoTranscurrido` | `recibirEventoTiempoCumplido(indice, sesion)` | ✅ |
| `OutBoundTiraLed` | Vista | `geartrace_api/geartrace/inv/Vista/OutBoundTiraLed.py` | `indiceLed`, `colorHex`, `estadoEncendido` | `enviarEncendidoLed(indice, color)`, `enviarApagadoLed(indice)` | ✅ |
| `OutBoundAlertaStock` | Vista | `geartrace_api/geartrace/inv/Vista/OutBoundAlertaStock.py` | `codigoArticuloCritico`, `stockActual` | `notificarStockCritico(codigo, stock)` | ✅ |
| `InBoundTemporizadorStock` | Vista | `geartrace_api/geartrace/inv/Vista/InBoundTemporizadorStock.py` | `fechaVerificacion`, `articulosBajoMinimo` | `recibirEventoVerificacionStock(fecha, sesion)` | ✅ |
| `OutBoundInterpreteVoz` | Vista | `geartrace_api/geartrace/inv/Vista/OutBoundInterpreteVoz.py` | `mensajeConfirmacion`, `ubicacionEncontrada`, `advertenciaStock` | `enviarConfirmacionVoz(mensaje)` | ✅ |
| `VistaApagarIndicadorLed` | Vista | `geartrace_web/inv/Vista/VistaApagarIndicadorLed.py` | `lblUbicacionIluminada`, `lblTiempoRestante` | `onConfirmarRetiroClick()`, `mostrarIndicadorApagado()` | ✅ |
| `ControladorGestionarCatalogoArticulos` | Controlador | `geartrace_api/geartrace/inv/Controlador/ControladorGestionarCatalogoArticulos.py` | `inventario`, `articulo`, `categoria`, `validarRol` | `guardarArticulo()`, `eliminarArticulo()` | ✅ |
| `ControladorAjustarStockFisico` | Controlador | `geartrace_api/geartrace/inv/Controlador/ControladorAjustarStockFisico.py` | `inventario`, `articulo`, `ajusteStock`, `validarRol` | `confirmarAjuste()`, `incrementarStock(codigoArticulo, cantidad)` | ✅ |
| `ControladorGestionarUbicacionesAlmacen` | Controlador | `geartrace_api/geartrace/inv/Controlador/ControladorGestionarUbicacionesAlmacen.py` | `caja`, `articulo`, `validarRol` | `asignarUbicacion()` | ✅ |
| `ControladorConfigurarIndicadorLed` | Controlador | `geartrace_api/geartrace/inv/Controlador/ControladorConfigurarIndicadorLed.py` | `caja`, `indicadorLED`, `tiraLed`, `validarRol` | `guardarConfiguracionLed()`, `probarLed()` | ✅ |
| `ControladorConsultarInventario` | Controlador | `geartrace_api/geartrace/inv/Controlador/ControladorConsultarInventario.py` | `inventario`, `articulo`, `categoria`, `caja`, `validarRol` | `filtrarInventario()`, `consultarDisponibilidad(codigoArticulo)` | ✅ |
| `ControladorRegistrarUsoRepuesto` | Controlador | `geartrace_api/geartrace/inv/Controlador/ControladorRegistrarUsoRepuesto.py` | `inventario`, `articulo`, `emitirAlertaStockBajo`, `validarRol` | `registrarConsumo()`, `descontarStock(codigoArticulo, cantidad)` | ✅ |
| `ControladorEmitirAlertaStockBajo` | Controlador | `geartrace_api/geartrace/inv/Controlador/ControladorEmitirAlertaStockBajo.py` | `articulo`, `alertaStock` | `verificarStockMinimo(sesion)`, `procesarVerificacionStock(fecha, sesion)`, `emitirAlerta(codigoArticulo)` | ✅ |
| `ControladorLocalizarArticulo` | Controlador | `geartrace_api/geartrace/inv/Controlador/ControladorLocalizarArticulo.py` | `articulo`, `caja`, `interpreteVoz`, `buscarArticulo`, `activarIndicadorLed`, `validarRol`, `auditoria` | `localizarArticulo(datos, sesion)`, `procesarComandoVoz(termino, sesion)` | ✅ |
| `ControladorBuscarArticulo` | Controlador | `geartrace_api/geartrace/inv/Controlador/ControladorBuscarArticulo.py` | `inventario`, `articulo` | `buscarArticulo()`, `buscarPorCriterio(criterio)` | ✅ |
| `ControladorActivarIndicadorLed` | Controlador | `geartrace_api/geartrace/inv/Controlador/ControladorActivarIndicadorLed.py` | `caja`, `indicadorLED`, `tiraLed` | `activarIndicador(codigoCaja)` | ✅ |
| `ControladorApagarIndicadorLed` | Controlador | `geartrace_api/geartrace/inv/Controlador/ControladorApagarIndicadorLed.py` | `indicadorLED`, `tiraLed`, `validarRol` | `confirmarRetiro(datos, sesion)`, `procesarTiempoCumplido(indiceLed, sesion)`, `apagarIndicador(indiceLed, sesion)` | ✅ |
| `Inventario` | Modelo | `geartrace_api/geartrace/inv/Modelo/Inventario.py` | `idInventario`, `fechaActualizacion`, `totalArticulos` | — | ✅ |
| `Categoria` | Modelo | `geartrace_api/geartrace/inv/Modelo/Categoria.py` | `idCategoria`, `nombre`, `descripcion` | — | ✅ |
| `Articulo` | Modelo | `geartrace_api/geartrace/inv/Modelo/Articulo.py` | `codigo`, `nombre`, `descripcion`, `stockActual`, `stockMinimo`, `precioUnitario`, `activo` | `consultarCoincidencias(criterio, sesion)`, `esStockBajo()` | ✅ |
| `Caja` | Modelo | `geartrace_api/geartrace/inv/Modelo/Caja.py` | `codigoCaja`, `estante`, `descripcion` | `consultarPorArticulo(codigoArticulo, sesion)` | ✅ |
| `IndicadorLED` | Modelo | `geartrace_api/geartrace/inv/Modelo/IndicadorLED.py` | `indiceLed`, `colorHex`, `encendido`, `tiempoLimite`, `fechaEncendido` | `consultarPorCaja(codigoCaja, sesion)` | ✅ |
| `AjusteStock` | Modelo | `geartrace_api/geartrace/inv/Modelo/AjusteStock.py` | `idAjuste`, `codigoArticulo`, `cantidadAnterior`, `cantidadContada`, `motivo`, `fechaHora`, `usuarioResponsable` | — | ✅ |

## SER

| Clase | Subpaquete | Archivo | Atributos | Operaciones | Resultado |
|---|---|---|---|---|---|
| `VistaSolicitarCita` | Vista | `geartrace_web/ser/Vista/VistaSolicitarCita.py` | `cmbVehiculoCliente`, `txtFechaPreferida`, `txtMotivoCita` | `onSolicitarCitaClick()`, `mostrarConfirmacionCita()` | ✅ |
| `VistaGestionarCitasTecnicas` | Vista | `geartrace_web/ser/Vista/VistaGestionarCitasTecnicas.py` | `tablaCitasPendientes`, `txtFechaProgramada` | `onProgramarCitaClick()`, `onCancelarCitaClick()`, `mostrarListadoCitas()` | ✅ |
| `VistaRegistrarVehiculo` | Vista | `geartrace_web/ser/Vista/VistaRegistrarVehiculo.py` | `txtPlaca`, `txtMarca`, `txtModelo`, `txtAnio`, `cmbClientePropietario` | `onGuardarVehiculoClick()`, `mostrarVehiculoRegistrado()` | ✅ |
| `VistaRegistrarOrdenTrabajo` | Vista | `geartrace_web/ser/Vista/VistaRegistrarOrdenTrabajo.py` | `txtPlacaVehiculo`, `txtKilometraje`, `txtMotivoIngreso`, `cmbMecanicoDisponible` | `onBuscarPlacaClick()`, `onConfirmarOrdenClick(datos)`, `mostrarFichaOrdenCreada(datos)`, `mostrarAlertaOrden(datos)`, `mostrarDatosVehiculoYMecanicos(datos)` | ✅ |
| `VistaAsignarMecanico` | Vista | `geartrace_web/ser/Vista/VistaAsignarMecanico.py` | `txtCodigoOrden`, `cmbMecanicoDisponible` | `onAsignarMecanicoClick()`, `mostrarMecanicoAsignado()` | ✅ |
| `VistaConsultarAvanceServicio` | Vista | `geartrace_web/ser/Vista/VistaConsultarAvanceServicio.py` | `txtPlacaOCodigoOrden`, `lblEstadoActualOrden`, `lblPorcentajeAvance` | `onConsultarAvanceClick()`, `mostrarAvanceServicio()` | ✅ |
| `VistaConsultarHistorialVehiculo` | Vista | `geartrace_web/ser/Vista/VistaConsultarHistorialVehiculo.py` | `txtPlacaVehiculo`, `tablaHistorialOrdenes` | `onConsultarHistorialClick()`, `mostrarHistorialVehiculo()` | ✅ |
| `VistaConsultarOrdenesAsignadas` | Vista | `geartrace_web/ser/Vista/VistaConsultarOrdenesAsignadas.py` | `tablaOrdenesMecanico`, `cmbFiltroEstado` | `onSeleccionarOrdenClick()`, `mostrarOrdenesAsignadas()` | ✅ |
| `VistaRegistrarDiagnostico` | Vista | `geartrace_web/ser/Vista/VistaRegistrarDiagnostico.py` | `txtCodigoOrden`, `txtHallazgosTecnicos`, `txtObservaciones` | `onGuardarDiagnosticoClick()`, `mostrarDiagnosticoRegistrado()` | ✅ |
| `VistaRegistrarActividadServicio` | Vista | `geartrace_web/ser/Vista/VistaRegistrarActividadServicio.py` | `txtCodigoOrden`, `txtDescripcionActividad`, `txtCodigoRepuesto`, `txtCantidadRepuesto` | `onRegistrarActividadClick()`, `mostrarActividadRegistrada()` | ✅ |
| `VistaActualizarAvanceServicio` | Vista | `geartrace_web/ser/Vista/VistaActualizarAvanceServicio.py` | `txtCodigoOrden`, `cmbNuevoEstadoOrden`, `txtNotaAvance` | `onActualizarAvanceClick()`, `mostrarEstadoActualizado()` | ✅ |
| `VistaCerrarOrdenTrabajo` | Vista | `geartrace_web/ser/Vista/VistaCerrarOrdenTrabajo.py` | `txtCodigoOrden`, `txtResumenFinalTrabajo` | `onCerrarOrdenClick()`, `mostrarConfirmacionCierre()` | ✅ |
| `ControladorSolicitarCita` | Controlador | `geartrace_api/geartrace/ser/Controlador/ControladorSolicitarCita.py` | `vehiculo`, `cita`, `gestionarClientes`, `validarRol` | `solicitarCita()` | ✅ |
| `ControladorGestionarCitasTecnicas` | Controlador | `geartrace_api/geartrace/ser/Controlador/ControladorGestionarCitasTecnicas.py` | `cita`, `validarRol`, `notificacionesServicio` | `programarCita()`, `cancelarCita()` | ✅ |
| `ControladorRegistrarVehiculo` | Controlador | `geartrace_api/geartrace/ser/Controlador/ControladorRegistrarVehiculo.py` | `vehiculo`, `gestionarClientes`, `validarRol` | `guardarVehiculo()`, `registrarVehiculo(placa)` | ✅ |
| `ControladorRegistrarOrdenTrabajo` | Controlador | `geartrace_api/geartrace/ser/Controlador/ControladorRegistrarOrdenTrabajo.py` | `vehiculo`, `ordenDeTrabajo`, `asignarMecanico`, `registrarVehiculo`, `validarRol` | `buscarPlaca(datos, sesion)`, `confirmarOrden(datos, sesion)`, `validarDatosOrden(datos, sesion)`, `generarCodigoOrden(sesion)` | ✅ |
| `ControladorAsignarMecanico` | Controlador | `geartrace_api/geartrace/ser/Controlador/ControladorAsignarMecanico.py` | `mecanico`, `ordenDeTrabajo`, `validarRol` | `asignarMecanico()`, `asignarMecanicoDisponible(codigoOrden, sesion)`, `consultarMecanicosDisponibles(sesion)` | ✅ |
| `ControladorConsultarAvanceServicio` | Controlador | `geartrace_api/geartrace/ser/Controlador/ControladorConsultarAvanceServicio.py` | `vehiculo`, `ordenDeTrabajo`, `validarRol` | `consultarAvance()`, `obtenerAvance(codigoOrden, sesion)`, `listarOrdenes(sesion)` | ✅ |
| `ControladorConsultarHistorialVehiculo` | Controlador | `geartrace_api/geartrace/ser/Controlador/ControladorConsultarHistorialVehiculo.py` | `vehiculo`, `ordenDeTrabajo`, `diagnostico`, `actividadServicio`, `validarRol` | `consultarHistorial()`, `obtenerHistorial(placa)`, `obtenerActividadesYRepuestos(codigoOrden)` | ✅ |
| `ControladorConsultarOrdenesAsignadas` | Controlador | `geartrace_api/geartrace/ser/Controlador/ControladorConsultarOrdenesAsignadas.py` | `mecanico`, `ordenDeTrabajo`, `validarRol` | `seleccionarOrden()` | ✅ |
| `ControladorRegistrarDiagnostico` | Controlador | `geartrace_api/geartrace/ser/Controlador/ControladorRegistrarDiagnostico.py` | `ordenDeTrabajo`, `diagnostico`, `validarRol` | `guardarDiagnostico()` | ✅ |
| `ControladorRegistrarActividadServicio` | Controlador | `geartrace_api/geartrace/ser/Controlador/ControladorRegistrarActividadServicio.py` | `ordenDeTrabajo`, `actividadServicio`, `registrarUsoRepuesto`, `validarRol` | `registrarActividad()` | ✅ |
| `ControladorActualizarAvanceServicio` | Controlador | `geartrace_api/geartrace/ser/Controlador/ControladorActualizarAvanceServicio.py` | `ordenDeTrabajo`, `validarRol`, `notificacionesServicio` | `actualizarAvance()` | ✅ |
| `ControladorCerrarOrdenTrabajo` | Controlador | `geartrace_api/geartrace/ser/Controlador/ControladorCerrarOrdenTrabajo.py` | `ordenDeTrabajo`, `validarRol` | `cerrarOrden()` | ✅ |
| `Vehiculo` | Modelo | `geartrace_api/geartrace/ser/Modelo/Vehiculo.py` | `placa`, `marca`, `modelo`, `anio`, `cedulaPropietario` | `consultarPorPlaca(placa, sesion)` | ✅ |
| `Cita` | Modelo | `geartrace_api/geartrace/ser/Modelo/Cita.py` | `idCita`, `fechaPreferida`, `fechaProgramada`, `motivo`, `estado` | — | ✅ |
| `Mecanico` | Modelo | `geartrace_api/geartrace/ser/Modelo/Mecanico.py` | `idMecanico`, `nombre`, `especialidad`, `disponible` | `consultarDisponibles(sesion)` | ✅ |
| `OrdenDeTrabajo` | Modelo | `geartrace_api/geartrace/ser/Modelo/OrdenDeTrabajo.py` | `codigoOrden`, `fechaIngreso`, `kilometraje`, `motivoIngreso`, `estado`, `porcentajeAvance`, `resumenFinal` | `consultarOrdenActiva(placa, sesion)`, `consultarUltimoKilometraje(placa, sesion)` | ✅ |
| `Diagnostico` | Modelo | `geartrace_api/geartrace/ser/Modelo/Diagnostico.py` | `idDiagnostico`, `hallazgosTecnicos`, `observaciones`, `fecha` | — | ✅ |
| `ActividadServicio` | Modelo | `geartrace_api/geartrace/ser/Modelo/ActividadServicio.py` | `idActividad`, `descripcion`, `tiempoInvertido`, `codigoRepuesto`, `cantidadRepuesto` | — | ✅ |

## ABA

| Clase | Subpaquete | Archivo | Atributos | Operaciones | Resultado |
|---|---|---|---|---|---|
| `VistaGestionarProveedores` | Vista | `geartrace_web/aba/Vista/VistaGestionarProveedores.py` | `txtRucProveedor`, `txtRazonSocial`, `txtContactoCorreo` | `onGuardarProveedorClick()`, `onEliminarProveedorClick()`, `mostrarListadoProveedores()` | ✅ |
| `VistaConsultarCatalogoProveedor` | Vista | `geartrace_web/aba/Vista/VistaConsultarCatalogoProveedor.py` | `cmbProveedor`, `tablaCatalogoArticulos` | `onSeleccionarProveedorClick()`, `mostrarCatalogoProveedor()` | ✅ |
| `VistaSolicitarReposicion` | Vista | `geartrace_web/aba/Vista/VistaSolicitarReposicion.py` | `cmbArticuloRequerido`, `txtCantidadSugerida`, `txtObservacionSolicitud` | `onEnviarSolicitudClick()`, `mostrarConfirmacionSolicitud()` | ✅ |
| `VistaEvaluarSolicitudReposicion` | Vista | `geartrace_web/aba/Vista/VistaEvaluarSolicitudReposicion.py` | `tablaSolicitudesPendientes`, `txtMotivoEvaluacion` | `onAprobarSolicitudClick()`, `onRechazarSolicitudClick()`, `mostrarEstadoSolicitud()` | ✅ |
| `VistaCrearPedidoReposicion` | Vista | `geartrace_web/aba/Vista/VistaCrearPedidoReposicion.py` | `cmbProveedorDestinatario`, `cmbArticuloCatalogo`, `txtCantidadSolicitada`, `tablaLineasPedido`, `lblTotalPedido` | `onAgregarArticuloClick(datos)`, `onConfirmarEmitirPedidoClick(datos)`, `mostrarResumenPedido(datos)`, `mostrarAlertaPedido(datos)`, `onSeleccionarProveedorClick()`, `mostrarCatalogo(datos)` | ✅ |
| `VistaRegistrarRecepcionPedido` | Vista | `geartrace_web/aba/Vista/VistaRegistrarRecepcionPedido.py` | `txtCodigoPedido`, `tablaDetalleRecepcion` | `onConfirmarRecepcionClick()`, `mostrarRecepcionRegistrada()` | ✅ |
| `VistaResponderOrdenCompra` | Vista | `geartrace_web/aba/Vista/VistaResponderOrdenCompra.py` | `txtCodigoOrdenCompra`, `cmbEstadoRespuesta`, `txtObservacionProveedor` | `onResponderOrdenClick()`, `mostrarConfirmacionRespuesta()` | ✅ |
| `VistaInformarFechaEntrega` | Vista | `geartrace_web/aba/Vista/VistaInformarFechaEntrega.py` | `txtCodigoOrdenCompra`, `txtFechaEntregaEstimada` | `onInformarFechaEntregaClick()`, `mostrarFechaRegistrada()` | ✅ |
| `InBoundTemporizadorEntrega` | Vista | `geartrace_api/geartrace/aba/Vista/InBoundTemporizadorEntrega.py` | `fechaVerificacion`, `pedidosVencidosDetectados` | `recibirEventoVerificacionPlazo(fecha, sesion)` | ✅ |
| `OutBoundNotificacionRetraso` | Vista | `geartrace_api/geartrace/aba/Vista/OutBoundNotificacionRetraso.py` | `codigoPedidoRetrasado`, `diasRetraso`, `destinatarioAlerta` | `notificarRetrasoEntrega(codigoPedido, dias)` | ✅ |
| `ControladorGestionarProveedores` | Controlador | `geartrace_api/geartrace/aba/Controlador/ControladorGestionarProveedores.py` | `proveedor`, `validarRol` | `guardarProveedor()`, `eliminarProveedor()` | ✅ |
| `ControladorConsultarCatalogoProveedor` | Controlador | `geartrace_api/geartrace/aba/Controlador/ControladorConsultarCatalogoProveedor.py` | `proveedor`, `consultarInventario`, `validarRol` | `seleccionarProveedor(datos, sesion)`, `obtenerCatalogo(proveedor)` | ✅ |
| `ControladorSolicitarReposicion` | Controlador | `geartrace_api/geartrace/aba/Controlador/ControladorSolicitarReposicion.py` | `solicitudReposicion`, `validarRol` | `enviarSolicitud()` | ✅ |
| `ControladorEvaluarSolicitudReposicion` | Controlador | `geartrace_api/geartrace/aba/Controlador/ControladorEvaluarSolicitudReposicion.py` | `solicitudReposicion`, `validarRol` | `aprobarSolicitud()`, `rechazarSolicitud()` | ✅ |
| `ControladorCrearPedidoReposicion` | Controlador | `geartrace_api/geartrace/aba/Controlador/ControladorCrearPedidoReposicion.py` | `proveedor`, `pedidoReposicion`, `lineaPedido`, `consultarCatalogoProveedor`, `consultarInventario`, `validarRol` | `agregarArticulo(datos, sesion)`, `confirmarEmitirPedido(datos, sesion)`, `seleccionarProveedor(datos, sesion)`, `validarCantidad(cantidad)`, `generarPdf(pedido, datos, sesion)` | ✅ |
| `ControladorRegistrarRecepcionPedido` | Controlador | `geartrace_api/geartrace/aba/Controlador/ControladorRegistrarRecepcionPedido.py` | `pedidoReposicion`, `lineaPedido`, `ajustarStockFisico`, `validarRol` | `confirmarRecepcion()` | ✅ |
| `ControladorResponderOrdenCompra` | Controlador | `geartrace_api/geartrace/aba/Controlador/ControladorResponderOrdenCompra.py` | `pedidoReposicion`, `validarRol` | `responderOrden()` | ✅ |
| `ControladorInformarFechaEntrega` | Controlador | `geartrace_api/geartrace/aba/Controlador/ControladorInformarFechaEntrega.py` | `pedidoReposicion`, `responderOrdenCompra`, `validarRol` | `informarFechaEntrega()` | ✅ |
| `ControladorNotificarRetrasoEntrega` | Controlador | `geartrace_api/geartrace/aba/Controlador/ControladorNotificarRetrasoEntrega.py` | `pedidoReposicion`, `notificacionRetraso` | `verificarPlazos(fecha, sesion)`, `notificarRetraso(codigoPedido)` | ✅ |
| `Proveedor` | Modelo | `geartrace_api/geartrace/aba/Modelo/Proveedor.py` | `ruc`, `razonSocial`, `correoContacto`, `telefono`, `activo` | — | ✅ |
| `PedidoReposicion` | Modelo | `geartrace_api/geartrace/aba/Modelo/PedidoReposicion.py` | `codigoPedido`, `fechaEmision`, `fechaEntregaEstimada`, `estado`, `total` | `calcularTotal()`, `tieneLineas()`, `emitir(sesion)`, `guardar(sesion)` | ✅ |
| `LineaPedido` | Modelo | `geartrace_api/geartrace/aba/Modelo/LineaPedido.py` | `codigoArticulo`, `cantidad`, `precioUnitario`, `subtotal` | `sumarCantidad(cantidad)` | ✅ |
| `SolicitudReposicion` | Modelo | `geartrace_api/geartrace/aba/Modelo/SolicitudReposicion.py` | `idSolicitud`, `codigoArticulo`, `cantidadSugerida`, `fechaSolicitud`, `estado`, `observacion` | — | ✅ |

## FIN

| Clase | Subpaquete | Archivo | Atributos | Operaciones | Resultado |
|---|---|---|---|---|---|
| `VistaEmitirFacturaInterna` | Vista | `geartrace_web/fin/Vista/VistaEmitirFacturaInterna.py` | `tablaOrdenesPendientes`, `txtCodigoOrdenSeleccionada`, `lblTotalComprobante` | `onSolicitarOrdenesPendientesClick()`, `onSeleccionarOrdenClick()`, `onEmitirComprobanteClick()`, `mostrarComprobanteEmitido(datos)`, `mostrarAlertaFacturacion(datos)`, `mostrarOrdenesPendientes(datos)` | ✅ |
| `VistaGenerarCargoServicio` | Vista | `geartrace_web/fin/Vista/VistaGenerarCargoServicio.py` | `txtCodigoOrden`, `txtConceptoServicio`, `lblMontoServicio` | `onCalcularCargoServicioClick()`, `mostrarCargoServicio()` | ✅ |
| `VistaGenerarCargoRepuesto` | Vista | `geartrace_web/fin/Vista/VistaGenerarCargoRepuesto.py` | `txtCodigoOrden`, `tablaRepuestosConsumidos`, `lblMontoRepuestos` | `onCalcularCargoRepuestoClick()`, `mostrarCargoRepuestos()` | ✅ |
| `VistaConsultarCargos` | Vista | `geartrace_web/fin/Vista/VistaConsultarCargos.py` | `txtCodigoOrden`, `tablaCargosOrden` | `onConsultarCargosClick()`, `mostrarListadoCargos()` | ✅ |
| `VistaRegistrarPago` | Vista | `geartrace_web/fin/Vista/VistaRegistrarPago.py` | `txtNumeroComprobante`, `txtMontoPagado`, `cmbMetodoPago` | `onRegistrarPagoClick()`, `mostrarConfirmacionPago()` | ✅ |
| `VistaConsultarTransacciones` | Vista | `geartrace_web/fin/Vista/VistaConsultarTransacciones.py` | `txtFechaInicio`, `txtFechaFin`, `tablaTransacciones` | `onFiltrarTransaccionesClick()`, `mostrarTransacciones()` | ✅ |
| `VistaAnularComprobante` | Vista | `geartrace_web/fin/Vista/VistaAnularComprobante.py` | `txtNumeroComprobante`, `txtMotivoAnulacion` | `onAnularComprobanteClick()`, `mostrarComprobanteAnulado()` | ✅ |
| `VistaConsultarComprobantes` | Vista | `geartrace_web/fin/Vista/VistaConsultarComprobantes.py` | `txtFiltroClienteOEstado`, `tablaComprobantes` | `onConsultarComprobantesClick()`, `mostrarListadoComprobantes(datos)` | ✅ |
| `OutBoundFacturacionElectronica` | Vista | `geartrace_api/geartrace/fin/Vista/OutBoundFacturacionElectronica.py` | `datosComprobante`, `firmaElectronica`, `motivoAnulacion` | `enviarComprobanteElectronico(comprobante)`, `enviarAnulacionElectronica(numeroComprobante, motivo)` | ✅ |
| `InBoundFacturacionElectronica` | Vista | `geartrace_api/geartrace/fin/Vista/InBoundFacturacionElectronica.py` | `numeroAutorizacion`, `estadoAutorizacion`, `fechaAutorizacion` | `recibirNotificacionAutorizacion(numeroComprobante, estado)`, `recibirResultadoAutorizacion(numeroAutorizacion)` | ✅ |
| `ControladorEmitirFacturaInterna` | Controlador | `geartrace_api/geartrace/fin/Controlador/ControladorEmitirFacturaInterna.py` | `comprobante`, `cargo`, `facturacionElectronica`, `generarCargoServicio`, `generarCargoRepuesto`, `consultarAvanceServicio`, `consultarHistorialVehiculo`, `gestionarClientes`, `validarRol`, `auditoria`, `notificacionesServicio` | `solicitarOrdenesPendientes(datos, sesion)`, `seleccionarOrden(datos, sesion)`, `emitirComprobante(datos, sesion)`, `procesarAutorizacion(numeroAutorizacion)`, `generarPdf(comprobante, datos, sesion)` | ✅ |
| `ControladorGenerarCargoServicio` | Controlador | `geartrace_api/geartrace/fin/Controlador/ControladorGenerarCargoServicio.py` | `cargo`, `validarRol`, `consultarHistorialVehiculo` | `calcularCargoServicio(sesion)`, `generarCargoServicio(codigoOrden, sesion)` | ✅ |
| `ControladorGenerarCargoRepuesto` | Controlador | `geartrace_api/geartrace/fin/Controlador/ControladorGenerarCargoRepuesto.py` | `cargo`, `validarRol`, `consultarHistorialVehiculo` | `calcularCargoRepuesto(sesion)`, `generarCargoRepuesto(codigoOrden, sesion)` | ✅ |
| `ControladorConsultarCargos` | Controlador | `geartrace_api/geartrace/fin/Controlador/ControladorConsultarCargos.py` | `cargo`, `validarRol` | `consultarCargos()` | ✅ |
| `ControladorRegistrarPago` | Controlador | `geartrace_api/geartrace/fin/Controlador/ControladorRegistrarPago.py` | `comprobante`, `pago`, `transaccionTerminal`, `validarRol`, `auditoria` | `registrarPago()` | ✅ |
| `ControladorConsultarTransacciones` | Controlador | `geartrace_api/geartrace/fin/Controlador/ControladorConsultarTransacciones.py` | `pago`, `comprobante`, `transaccionTerminal`, `validarRol` | `filtrarTransacciones()` | ✅ |
| `ControladorAnularComprobante` | Controlador | `geartrace_api/geartrace/fin/Controlador/ControladorAnularComprobante.py` | `comprobante`, `facturacionElectronica`, `consultarComprobantes`, `validarRol`, `auditoria` | `anularComprobante()`, `procesarResultadoAnulacion(numero)` | ✅ |
| `ControladorConsultarComprobantes` | Controlador | `geartrace_api/geartrace/fin/Controlador/ControladorConsultarComprobantes.py` | `comprobante`, `gestionarClientes`, `validarRol` | `consultarComprobantes(datos, sesion)`, `obtenerComprobante(numero, datos, sesion)` | ✅ |
| `Comprobante` | Modelo | `geartrace_api/geartrace/fin/Modelo/Comprobante.py` | `numeroComprobante`, `fechaEmision`, `total`, `estado`, `numeroAutorizacion`, `motivoAnulacion`, `codigoOrden`, `cedulaCliente` | `obtenerOrdenesFacturadas(sesion)`, `consolidarCargos(cargos)`, `guardar(sesion)` | ✅ |
| `Cargo` | Modelo | `geartrace_api/geartrace/fin/Modelo/Cargo.py` | `idCargo`, `tipo`, `concepto`, `monto`, `codigoOrden` | — | ✅ |
| `Pago` | Modelo | `geartrace_api/geartrace/fin/Modelo/Pago.py` | `idPago`, `monto`, `metodoPago`, `fechaPago` | — | ✅ |
| `TransaccionTerminal` | Modelo | `geartrace_api/geartrace/fin/Modelo/TransaccionTerminal.py` | `codigoAutorizacion`, `resultado`, `monto`, `fechaHora` | — | ✅ |

## CLI

| Clase | Subpaquete | Archivo | Atributos | Operaciones | Resultado |
|---|---|---|---|---|---|
| `VistaRegistrarCuentaCliente` | Vista | `geartrace_web/cli/Vista/VistaRegistrarCuentaCliente.py` | `txtCedulaRuc`, `txtNombresCompletos`, `txtCorreoElectronico`, `txtContrasenaCuenta` | `onRegistrarCuentaClick()`, `mostrarConfirmacionCuenta()` | ✅ |
| `VistaGestionarDatosClientes` | Vista | `geartrace_web/cli/Vista/VistaGestionarDatosClientes.py` | `txtBusquedaCliente`, `txtTelefono`, `txtDireccion`, `txtCorreoElectronico` | `onGuardarDatosClienteClick()`, `mostrarFichaCliente()` | ✅ |
| `VistaRegistrarSolicitudReclamo` | Vista | `geartrace_web/cli/Vista/VistaRegistrarSolicitudReclamo.py` | `cmbTipoRegistro`, `txtAsunto`, `txtDescripcionDetalle` | `onEnviarSolicitudReclamoClick()`, `mostrarConfirmacionRegistro()` | ✅ |
| `VistaNotificacionesServicio` | Vista | `geartrace_web/cli/Vista/VistaNotificacionesServicio.py` | `tablaNotificacionesCliente`, `lblEstadoNotificacion` | `onConsultarNotificacionesClick()`, `mostrarNotificacionesServicio()` | ✅ |
| `VistaGestionarSolicitudesReclamos` | Vista | `geartrace_web/cli/Vista/VistaGestionarSolicitudesReclamos.py` | `tablaSolicitudesPendientes`, `cmbEstadoResolucion`, `txtRespuestaGerencia` | `onAtenderSolicitudClick()`, `mostrarListadoSolicitudes()` | ✅ |
| `ControladorRegistrarCuentaCliente` | Controlador | `geartrace_api/geartrace/cli/Controlador/ControladorRegistrarCuentaCliente.py` | `cliente`, `cuentaCliente`, `gestionarClientes`, `validarRol` | `registrarCuenta()` | ✅ |
| `ControladorGestionarClientes` | Controlador | `geartrace_api/geartrace/cli/Controlador/ControladorGestionarClientes.py` | `cliente`, `validarRol` | `guardarDatosCliente()`, `obtenerCliente(cedulaRuc)` | ✅ |
| `ControladorRegistrarSolicitudReclamo` | Controlador | `geartrace_api/geartrace/cli/Controlador/ControladorRegistrarSolicitudReclamo.py` | `cliente`, `solicitudReclamo`, `validarRol` | `enviarSolicitudReclamo()` | ✅ |
| `ControladorNotificacionesServicio` | Controlador | `geartrace_api/geartrace/cli/Controlador/ControladorNotificacionesServicio.py` | `cliente`, `notificacionServicio`, `validarRol` | `consultarNotificaciones()`, `registrarNotificacion(cedulaCliente, mensaje)` | ✅ |
| `ControladorGestionarSolicitudesReclamos` | Controlador | `geartrace_api/geartrace/cli/Controlador/ControladorGestionarSolicitudesReclamos.py` | `solicitudReclamo`, `notificacionServicio`, `validarRol` | `atenderSolicitud()` | ✅ |
| `Cliente` | Modelo | `geartrace_api/geartrace/cli/Modelo/Cliente.py` | `cedulaRuc`, `nombresCompletos`, `telefono`, `direccion`, `correo` | — | ✅ |
| `CuentaCliente` | Modelo | `geartrace_api/geartrace/cli/Modelo/CuentaCliente.py` | `correo`, `contrasenaCifrada`, `fechaRegistro`, `activa` | — | ✅ |
| `SolicitudReclamo` | Modelo | `geartrace_api/geartrace/cli/Modelo/SolicitudReclamo.py` | `idSolicitud`, `tipo`, `asunto`, `descripcion`, `estado`, `respuesta` | — | ✅ |
| `NotificacionServicio` | Modelo | `geartrace_api/geartrace/cli/Modelo/NotificacionServicio.py` | `idNotificacion`, `mensaje`, `fechaEnvio`, `leida` | — | ✅ |

## SEG

| Clase | Subpaquete | Archivo | Atributos | Operaciones | Resultado |
|---|---|---|---|---|---|
| `VistaIniciarSesion` | Vista | `geartrace_web/seg/Vista/VistaIniciarSesion.py` | `txtNombreUsuario`, `txtContrasena`, `lblMensajeAcceso` | `onIniciarSesionClick()`, `mostrarErrorAutenticacion(datos)` | ✅ |
| `VistaValidarCredencialesRol` | Vista | `geartrace_web/seg/Vista/VistaValidarCredencialesRol.py` | `lblUsuarioAutenticado`, `lblRolVerificado` | `onVerificarPermisoClick()`, `mostrarResultadoValidacion()` | ✅ |
| `VistaCerrarSesion` | Vista | `geartrace_web/seg/Vista/VistaCerrarSesion.py` | `lblUsuarioActual` | `onCerrarSesionClick()`, `mostrarSesionCerrada(datos)` | ✅ |
| `VistaPerfilContrasena` | Vista | `geartrace_web/seg/Vista/VistaPerfilContrasena.py` | `txtNombreMostrar`, `txtContrasenaActual`, `txtContrasenaNueva` | `onActualizarPerfilClick()`, `onCambiarContrasenaClick()`, `mostrarConfirmacionPerfil()` | ✅ |
| `VistaGestionarCuentasUsuario` | Vista | `geartrace_web/seg/Vista/VistaGestionarCuentasUsuario.py` | `txtNombreUsuario`, `txtCorreoUsuario`, `chkCuentaActiva` | `onGuardarUsuarioClick()`, `mostrarListadoUsuarios()` | ✅ |
| `VistaAsignarRolesPermisos` | Vista | `geartrace_web/seg/Vista/VistaAsignarRolesPermisos.py` | `cmbUsuarioSeleccionado`, `cmbRolAsignado`, `tablaPermisosRol` | `onAsignarRolPermisosClick()`, `mostrarPermisosAsignados()` | ✅ |
| `VistaConsultarAuditoria` | Vista | `geartrace_web/seg/Vista/VistaConsultarAuditoria.py` | `txtFiltroUsuario`, `txtFechaConsulta`, `tablaRegistroAuditoria` | `onFiltrarAuditoriaClick()`, `mostrarRegistrosAuditoria()` | ✅ |
| `ControladorIniciarSesion` | Controlador | `geartrace_api/geartrace/seg/Controlador/ControladorIniciarSesion.py` | `usuario`, `sesion`, `validarRol`, `auditoria` | `iniciarSesion(datos, sesion)` | ✅ |
| `ControladorValidarRol` | Controlador | `geartrace_api/geartrace/seg/Controlador/ControladorValidarRol.py` | `usuario`, `rol`, `permiso` | `verificarPermiso()`, `validarRol(usuario, permiso)` | ✅ |
| `ControladorCerrarSesion` | Controlador | `geartrace_api/geartrace/seg/Controlador/ControladorCerrarSesion.py` | `sesion`, `auditoria` | `cerrarSesion(datos, sesion)` | ✅ |
| `ControladorPerfilContrasena` | Controlador | `geartrace_api/geartrace/seg/Controlador/ControladorPerfilContrasena.py` | `usuario` | `actualizarPerfil()`, `cambiarContrasena()` | ✅ |
| `ControladorGestionarCuentasUsuario` | Controlador | `geartrace_api/geartrace/seg/Controlador/ControladorGestionarCuentasUsuario.py` | `usuario`, `asignarRolesPermisos`, `auditoria` | `guardarUsuario()` | ✅ |
| `ControladorAsignarRolesPermisos` | Controlador | `geartrace_api/geartrace/seg/Controlador/ControladorAsignarRolesPermisos.py` | `usuario`, `rol`, `permiso` | `asignarRolPermisos()`, `asignarRolInicial(usuario)` | ✅ |
| `ControladorAuditoria` | Controlador | `geartrace_api/geartrace/seg/Controlador/ControladorAuditoria.py` | `registroAuditoria` | `filtrarAuditoria(datos, sesion)`, `registrarAccion(usuario, accion, sesion)` | ✅ |
| `Usuario` | Modelo | `geartrace_api/geartrace/seg/Modelo/Usuario.py` | `idUsuario`, `nombreUsuario`, `correo`, `contrasenaCifrada`, `activo` | — | ✅ |
| `Rol` | Modelo | `geartrace_api/geartrace/seg/Modelo/Rol.py` | `idRol`, `nombre`, `descripcion` | — | ✅ |
| `Permiso` | Modelo | `geartrace_api/geartrace/seg/Modelo/Permiso.py` | `idPermiso`, `nombre`, `descripcion` | — | ✅ |
| `Sesion` | Modelo | `geartrace_api/geartrace/seg/Modelo/Sesion.py` | `idSesion`, `token`, `fechaInicio`, `fechaExpiracion` | — | ✅ |
| `RegistroAuditoria` | Modelo | `geartrace_api/geartrace/seg/Modelo/RegistroAuditoria.py` | `idRegistro`, `accion`, `fechaHora`, `detalle` | — | ✅ |
| `Gerente` | Modelo | `geartrace_api/geartrace/seg/Modelo/Gerente.py` | `areaResponsable` | — | ✅ |

# Catálogo exacto de clases por módulo (extraído del draw.io oficial)

Fuente: archivo de Drive "Diagrama de Paquetes- Arquitectura MVC- MBC" (id 1ehpLanInQxuGINsSkAGu0cW9dKwO_zzr, versión del 2026-12-07), pestañas por módulo. Generado automáticamente; la versión legible por máquina es `docs/clases.json`.

Notación: `-` atributo (privado en UML), `+` operación. Copia los nombres EXACTOS (mayúsculas, tildes no hay). Tipos UML → Python: String→str, int→int, decimal→Decimal, Date→datetime/date, boolean→bool.

Las clases de "paquetes externos" están dibujadas en el módulo que las usa, pero se IMPLEMENTAN en su módulo dueño (no se duplican). Allí no llevan atributos: solo indican qué operaciones se reutilizan.

## INV · Gestión de Inventario y Almacén (pestaña «INV - Inventario y Almacén»)

### Vista

**VistaGestionarCatalogoArticulos**
- Atributos: `txtCodigoArticulo`, `txtNombreArticulo`, `cmbCategoria`, `txtStockMinimo`
- Operaciones: `onGuardarArticuloClick()`, `onEliminarArticuloClick()`, `mostrarCatalogo()`

**VistaAjustarStockFisico**
- Atributos: `txtCodigoArticulo`, `txtCantidadFisica`, `txtMotivoAjuste`
- Operaciones: `onConfirmarAjusteClick()`, `mostrarStockActualizado()`

**VistaGestionarUbicacionesAlmacen**
- Atributos: `txtCodigoCaja`, `txtEstante`, `cmbArticuloAsignado`
- Operaciones: `onAsignarUbicacionClick()`, `mostrarMapaUbicaciones()`

**VistaConfigurarIndicadorLed**
- Atributos: `cmbCaja`, `txtIndiceLed`, `txtColorHex`
- Operaciones: `onGuardarConfiguracionLedClick()`, `onProbarLedClick()`

**VistaConsultarInventario**
- Atributos: `txtFiltroBusqueda`, `cmbCategoriaFiltro`, `tablaInventario`
- Operaciones: `onFiltrarInventarioClick()`, `mostrarListadoInventario()`

**VistaRegistrarUsoRepuesto**
- Atributos: `txtCodigoArticulo`, `txtCantidadUsada`
- Operaciones: `onRegistrarConsumoClick()`, `mostrarConsumoRegistrado()`

**VistaEmitirAlertaStockBajo**
- Atributos: `tablaArticulosCriticos`, `lblMensajeAlertaStock`
- Operaciones: `onVerificarStockMinimoClick()`, `mostrarAlertaStockBajo()`

**VistaLocalizarArticulo**
- Atributos: `txtTerminoBusqueda`, `lblUbicacionCaja`, `lblStockDisponible`
- Operaciones: `onLocalizarArticuloClick()`, `mostrarUbicacionExacta()`, `mostrarMensaje(texto)`

**VistaBuscarArticulo**
- Atributos: `txtCriterioBusqueda`, `tablaResultadosBusqueda`
- Operaciones: `onBuscarArticuloClick()`, `mostrarCoincidencias()`, `mostrarErrorBusqueda()`

**InBoundInterpreteVoz** «boundary»
- Atributos: `comandoVozRecibido`, `terminoPiezaExtraido`
- Operaciones: `recibirComandoVoz(comando)`

**InBoundTemporizadorLed** «boundary»
- Atributos: `indiceLedExpirado`, `tiempoTranscurrido`
- Operaciones: `recibirEventoTiempoCumplido(indice)`

**OutBoundTiraLed** «boundary»
- Atributos: `indiceLed`, `colorHex`, `estadoEncendido`
- Operaciones: `enviarEncendidoLed(indice, color)`, `enviarApagadoLed(indice)`

**OutBoundAlertaStock** «boundary»
- Atributos: `codigoArticuloCritico`, `stockActual`
- Operaciones: `notificarStockCritico(codigo, stock)`

**InBoundTemporizadorStock** «boundary»
- Atributos: `fechaVerificacion`, `articulosBajoMinimo`
- Operaciones: `recibirEventoVerificacionStock(fecha)`

**OutBoundInterpreteVoz** «boundary»
- Atributos: `mensajeConfirmacion`, `ubicacionEncontrada`, `advertenciaStock`
- Operaciones: `enviarConfirmacionVoz(mensaje)`

**VistaApagarIndicadorLed**
- Atributos: `lblUbicacionIluminada`, `lblTiempoRestante`
- Operaciones: `onConfirmarRetiroClick()`, `mostrarIndicadorApagado()`

### Controlador

**ControladorGestionarCatalogoArticulos**
- Atributos: `inventario: Inventario`, `articulo: Articulo`, `categoria: Categoria`, `validarRol: ControladorValidarRol`
- Operaciones: `guardarArticulo()`, `eliminarArticulo()`

**ControladorAjustarStockFisico**
- Atributos: `inventario: Inventario`, `articulo: Articulo`, `ajusteStock: AjusteStock`, `validarRol: ControladorValidarRol`
- Operaciones: `confirmarAjuste()`, `incrementarStock(codigoArticulo, cantidad)`

**ControladorGestionarUbicacionesAlmacen**
- Atributos: `caja: Caja`, `articulo: Articulo`, `validarRol: ControladorValidarRol`
- Operaciones: `asignarUbicacion()`

**ControladorConfigurarIndicadorLed**
- Atributos: `caja: Caja`, `indicadorLED: IndicadorLED`, `tiraLed: OutBoundTiraLed`, `validarRol: ControladorValidarRol`
- Operaciones: `guardarConfiguracionLed()`, `probarLed()`

**ControladorConsultarInventario**
- Atributos: `inventario: Inventario`, `articulo: Articulo`, `categoria: Categoria`, `caja: Caja`, `validarRol: ControladorValidarRol`
- Operaciones: `filtrarInventario()`, `consultarDisponibilidad(codigoArticulo)`

**ControladorRegistrarUsoRepuesto**
- Atributos: `inventario: Inventario`, `articulo: Articulo`, `emitirAlertaStockBajo: ControladorEmitirAlertaStockBajo`, `validarRol: ControladorValidarRol`
- Operaciones: `registrarConsumo()`, `descontarStock(codigoArticulo, cantidad)`

**ControladorEmitirAlertaStockBajo**
- Atributos: `articulo: Articulo`, `alertaStock: OutBoundAlertaStock`
- Operaciones: `verificarStockMinimo()`, `procesarVerificacionStock(fecha)`, `emitirAlerta(codigoArticulo)`

**ControladorLocalizarArticulo**
- Atributos: `articulo: Articulo`, `caja: Caja`, `interpreteVoz: OutBoundInterpreteVoz`, `buscarArticulo: ControladorBuscarArticulo`, `activarIndicadorLed: ControladorActivarIndicadorLed`, `validarRol: ControladorValidarRol`, `auditoria: ControladorAuditoria`
- Operaciones: `localizarArticulo()`, `procesarComandoVoz(termino)`

**ControladorBuscarArticulo**
- Atributos: `inventario: Inventario`, `articulo: Articulo`
- Operaciones: `buscarArticulo()`, `buscarPorCriterio(criterio)`

**ControladorActivarIndicadorLed**
- Atributos: `caja: Caja`, `indicadorLED: IndicadorLED`, `tiraLed: OutBoundTiraLed`
- Operaciones: `activarIndicador(codigoCaja)`

**ControladorApagarIndicadorLed**
- Atributos: `indicadorLED: IndicadorLED`, `tiraLed: OutBoundTiraLed`
- Operaciones: `confirmarRetiro()`, `procesarTiempoCumplido(indiceLed)`, `apagarIndicador(indiceLed)`

### Modelo

**Inventario**
- Atributos: `idInventario: int`, `fechaActualizacion: Date`, `totalArticulos: int`
- Operaciones: —

**Categoria**
- Atributos: `idCategoria: int`, `nombre: String`, `descripcion: String`
- Operaciones: —

**Articulo**
- Atributos: `codigo: String`, `nombre: String`, `descripcion: String`, `stockActual: int`, `stockMinimo: int`, `precioUnitario: decimal`, `activo: boolean`
- Operaciones: `consultarCoincidencias(criterio)`, `esStockBajo()`

**Caja**
- Atributos: `codigoCaja: String`, `estante: String`, `descripcion: String`
- Operaciones: `consultarPorArticulo(codigoArticulo)`

**IndicadorLED**
- Atributos: `indiceLed: int`, `colorHex: String`, `encendido: boolean`, `tiempoLimite: int`
- Operaciones: `consultarPorCaja(codigoCaja)`

**AjusteStock**
- Atributos: `idAjuste: int`, `codigoArticulo: String`, `cantidadAnterior: int`, `cantidadContada: int`, `motivo: String`, `fechaHora: Date`, `usuarioResponsable: String`
- Operaciones: —

### Paquetes externos usados (se implementan en su módulo dueño)

- Gestión de Usuarios y Seguridad / Controlador / **ControladorValidarRol**: `verificarPermiso()`, `validarRol(usuario, permiso)`
- Gestión de Usuarios y Seguridad / Controlador / **ControladorAuditoria**: `filtrarAuditoria()`, `registrarAccion(usuario, accion)`

### Relaciones del Modelo (sin multiplicidades en el diagrama)

- agregación: Categoria agrega a Articulo (rombo vacío en Categoria)
- asociación navegable Articulo -> Caja
- composición: Caja compone a IndicadorLED (rombo lleno en Caja)
- composición: Inventario compone a Articulo (rombo lleno en Inventario)
- asociación AjusteStock — Articulo

### Dependencias (flechas punteadas)

- ControladorLocalizarArticulo ..> ControladorBuscarArticulo
- ControladorLocalizarArticulo ..> ControladorActivarIndicadorLed
- ControladorRegistrarUsoRepuesto ..> ControladorEmitirAlertaStockBajo
- VistaGestionarCatalogoArticulos ..> ControladorGestionarCatalogoArticulos
- VistaAjustarStockFisico ..> ControladorAjustarStockFisico
- VistaGestionarUbicacionesAlmacen ..> ControladorGestionarUbicacionesAlmacen
- VistaConfigurarIndicadorLed ..> ControladorConfigurarIndicadorLed
- VistaConsultarInventario ..> ControladorConsultarInventario
- VistaRegistrarUsoRepuesto ..> ControladorRegistrarUsoRepuesto
- VistaEmitirAlertaStockBajo ..> ControladorEmitirAlertaStockBajo
- VistaLocalizarArticulo ..> ControladorLocalizarArticulo
- VistaBuscarArticulo ..> ControladorBuscarArticulo
- InBoundInterpreteVoz ..> ControladorLocalizarArticulo
- InBoundTemporizadorLed ..> ControladorApagarIndicadorLed
- ControladorConfigurarIndicadorLed ..> OutBoundTiraLed
- ControladorActivarIndicadorLed ..> OutBoundTiraLed
- ControladorApagarIndicadorLed ..> OutBoundTiraLed
- ControladorEmitirAlertaStockBajo ..> OutBoundAlertaStock
- ControladorGestionarCatalogoArticulos ..> Inventario
- ControladorGestionarCatalogoArticulos ..> Articulo
- ControladorGestionarCatalogoArticulos ..> Categoria
- ControladorAjustarStockFisico ..> Inventario
- ControladorAjustarStockFisico ..> Articulo
- ControladorGestionarUbicacionesAlmacen ..> Caja
- ControladorGestionarUbicacionesAlmacen ..> Articulo
- ControladorConfigurarIndicadorLed ..> Caja
- ControladorConfigurarIndicadorLed ..> IndicadorLED
- ControladorConsultarInventario ..> Inventario
- ControladorConsultarInventario ..> Articulo
- ControladorConsultarInventario ..> Categoria
- ControladorConsultarInventario ..> Caja
- ControladorRegistrarUsoRepuesto ..> Inventario
- ControladorRegistrarUsoRepuesto ..> Articulo
- ControladorEmitirAlertaStockBajo ..> Articulo
- ControladorLocalizarArticulo ..> Articulo
- ControladorLocalizarArticulo ..> Caja
- ControladorBuscarArticulo ..> Inventario
- ControladorBuscarArticulo ..> Articulo
- ControladorActivarIndicadorLed ..> Caja
- ControladorActivarIndicadorLed ..> IndicadorLED
- ControladorApagarIndicadorLed ..> IndicadorLED
- ControladorGestionarCatalogoArticulos ..> ControladorValidarRol
- ControladorAjustarStockFisico ..> ControladorValidarRol
- ControladorGestionarUbicacionesAlmacen ..> ControladorValidarRol
- ControladorConfigurarIndicadorLed ..> ControladorValidarRol
- ControladorConsultarInventario ..> ControladorValidarRol
- ControladorRegistrarUsoRepuesto ..> ControladorValidarRol
- ControladorLocalizarArticulo ..> ControladorValidarRol
- ControladorLocalizarArticulo ..> ControladorAuditoria
- InBoundTemporizadorStock ..> ControladorEmitirAlertaStockBajo
- ControladorLocalizarArticulo ..> OutBoundInterpreteVoz
- VistaApagarIndicadorLed ..> ControladorApagarIndicadorLed
- ControladorAjustarStockFisico ..> AjusteStock

## SER · Gestión de Vehículos y Servicio Técnico (pestaña «SER - Vehículos y Servicio Técnico»)

### Vista

**VistaSolicitarCita**
- Atributos: `cmbVehiculoCliente`, `txtFechaPreferida`, `txtMotivoCita`
- Operaciones: `onSolicitarCitaClick()`, `mostrarConfirmacionCita()`

**VistaGestionarCitasTecnicas**
- Atributos: `tablaCitasPendientes`, `txtFechaProgramada`
- Operaciones: `onProgramarCitaClick()`, `onCancelarCitaClick()`, `mostrarListadoCitas()`

**VistaRegistrarVehiculo**
- Atributos: `txtPlaca`, `txtMarca`, `txtModelo`, `txtAnio`, `cmbClientePropietario`
- Operaciones: `onGuardarVehiculoClick()`, `mostrarVehiculoRegistrado()`

**VistaRegistrarOrdenTrabajo**
- Atributos: `txtPlacaVehiculo`, `txtKilometraje`, `txtMotivoIngreso`, `cmbMecanicoDisponible`
- Operaciones: `onBuscarPlacaClick()`, `onConfirmarOrdenClick()`, `mostrarFichaOrdenCreada()`, `mostrarAlertaOrden()`, `mostrarDatosVehiculoYMecanicos()`

**VistaAsignarMecanico**
- Atributos: `txtCodigoOrden`, `cmbMecanicoDisponible`
- Operaciones: `onAsignarMecanicoClick()`, `mostrarMecanicoAsignado()`

**VistaConsultarAvanceServicio**
- Atributos: `txtPlacaOCodigoOrden`, `lblEstadoActualOrden`, `lblPorcentajeAvance`
- Operaciones: `onConsultarAvanceClick()`, `mostrarAvanceServicio()`

**VistaConsultarHistorialVehiculo**
- Atributos: `txtPlacaVehiculo`, `tablaHistorialOrdenes`
- Operaciones: `onConsultarHistorialClick()`, `mostrarHistorialVehiculo()`

**VistaConsultarOrdenesAsignadas**
- Atributos: `tablaOrdenesMecanico`, `cmbFiltroEstado`
- Operaciones: `onSeleccionarOrdenClick()`, `mostrarOrdenesAsignadas()`

**VistaRegistrarDiagnostico**
- Atributos: `txtCodigoOrden`, `txtHallazgosTecnicos`, `txtObservaciones`
- Operaciones: `onGuardarDiagnosticoClick()`, `mostrarDiagnosticoRegistrado()`

**VistaRegistrarActividadServicio**
- Atributos: `txtCodigoOrden`, `txtDescripcionActividad`, `txtCodigoRepuesto`, `txtCantidadRepuesto`
- Operaciones: `onRegistrarActividadClick()`, `mostrarActividadRegistrada()`

**VistaActualizarAvanceServicio**
- Atributos: `txtCodigoOrden`, `cmbNuevoEstadoOrden`, `txtNotaAvance`
- Operaciones: `onActualizarAvanceClick()`, `mostrarEstadoActualizado()`

**VistaCerrarOrdenTrabajo**
- Atributos: `txtCodigoOrden`, `txtResumenFinalTrabajo`
- Operaciones: `onCerrarOrdenClick()`, `mostrarConfirmacionCierre()`

### Controlador

**ControladorSolicitarCita**
- Atributos: `vehiculo: Vehiculo`, `cita: Cita`, `gestionarClientes: ControladorGestionarClientes`, `validarRol: ControladorValidarRol`
- Operaciones: `solicitarCita()`

**ControladorGestionarCitasTecnicas**
- Atributos: `cita: Cita`, `validarRol: ControladorValidarRol`, `notificacionesServicio: ControladorNotificacionesServicio`
- Operaciones: `programarCita()`, `cancelarCita()`

**ControladorRegistrarVehiculo**
- Atributos: `vehiculo: Vehiculo`, `gestionarClientes: ControladorGestionarClientes`, `validarRol: ControladorValidarRol`
- Operaciones: `guardarVehiculo()`, `registrarVehiculo(placa)`

**ControladorRegistrarOrdenTrabajo**
- Atributos: `vehiculo: Vehiculo`, `ordenDeTrabajo: OrdenDeTrabajo`, `asignarMecanico: ControladorAsignarMecanico`, `registrarVehiculo: ControladorRegistrarVehiculo`, `validarRol: ControladorValidarRol`
- Operaciones: `buscarPlaca()`, `confirmarOrden()`, `validarDatosOrden()`, `generarCodigoOrden()`

**ControladorAsignarMecanico**
- Atributos: `mecanico: Mecanico`, `ordenDeTrabajo: OrdenDeTrabajo`, `validarRol: ControladorValidarRol`
- Operaciones: `asignarMecanico()`, `asignarMecanicoDisponible(codigoOrden)`, `consultarMecanicosDisponibles()`

**ControladorConsultarAvanceServicio**
- Atributos: `vehiculo: Vehiculo`, `ordenDeTrabajo: OrdenDeTrabajo`, `validarRol: ControladorValidarRol`
- Operaciones: `consultarAvance()`, `obtenerAvance(codigoOrden)`, `listarOrdenes()`

**ControladorConsultarHistorialVehiculo**
- Atributos: `vehiculo: Vehiculo`, `ordenDeTrabajo: OrdenDeTrabajo`, `diagnostico: Diagnostico`, `actividadServicio: ActividadServicio`, `validarRol: ControladorValidarRol`
- Operaciones: `consultarHistorial()`, `obtenerHistorial(placa)`, `obtenerActividadesYRepuestos(codigoOrden)`

**ControladorConsultarOrdenesAsignadas**
- Atributos: `mecanico: Mecanico`, `ordenDeTrabajo: OrdenDeTrabajo`, `validarRol: ControladorValidarRol`
- Operaciones: `seleccionarOrden()`

**ControladorRegistrarDiagnostico**
- Atributos: `ordenDeTrabajo: OrdenDeTrabajo`, `diagnostico: Diagnostico`, `validarRol: ControladorValidarRol`
- Operaciones: `guardarDiagnostico()`

**ControladorRegistrarActividadServicio**
- Atributos: `ordenDeTrabajo: OrdenDeTrabajo`, `actividadServicio: ActividadServicio`, `registrarUsoRepuesto: ControladorRegistrarUsoRepuesto`, `validarRol: ControladorValidarRol`
- Operaciones: `registrarActividad()`

**ControladorActualizarAvanceServicio**
- Atributos: `ordenDeTrabajo: OrdenDeTrabajo`, `validarRol: ControladorValidarRol`, `notificacionesServicio: ControladorNotificacionesServicio`
- Operaciones: `actualizarAvance()`

**ControladorCerrarOrdenTrabajo**
- Atributos: `ordenDeTrabajo: OrdenDeTrabajo`, `validarRol: ControladorValidarRol`
- Operaciones: `cerrarOrden()`

### Modelo

**Vehiculo**
- Atributos: `placa: String`, `marca: String`, `modelo: String`, `anio: int`, `cedulaPropietario: String`
- Operaciones: `consultarPorPlaca(placa)`

**Cita**
- Atributos: `idCita: int`, `fechaPreferida: Date`, `fechaProgramada: Date`, `motivo: String`, `estado: String`
- Operaciones: —

**Mecanico**
- Atributos: `idMecanico: int`, `nombre: String`, `especialidad: String`, `disponible: boolean`
- Operaciones: `consultarDisponibles()`

**OrdenDeTrabajo**
- Atributos: `codigoOrden: String`, `fechaIngreso: Date`, `kilometraje: int`, `motivoIngreso: String`, `estado: String`, `porcentajeAvance: int`, `resumenFinal: String`
- Operaciones: `consultarOrdenActiva(placa)`, `consultarUltimoKilometraje(placa)`

**Diagnostico**
- Atributos: `idDiagnostico: int`, `hallazgosTecnicos: String`, `observaciones: String`, `fecha: Date`
- Operaciones: —

**ActividadServicio**
- Atributos: `idActividad: int`, `descripcion: String`, `tiempoInvertido: decimal`, `codigoRepuesto: String`, `cantidadRepuesto: int`
- Operaciones: —

### Paquetes externos usados (se implementan en su módulo dueño)

- Gestión de Clientes / Controlador / **ControladorGestionarClientes**: `guardarDatosCliente()`, `obtenerCliente(cedulaRuc)`
- Gestión de Clientes / Controlador / **ControladorNotificacionesServicio**: `consultarNotificaciones()`, `registrarNotificacion(cedulaCliente, mensaje)`
- Gestión de Inventario y Almacén / Controlador / **ControladorRegistrarUsoRepuesto**: `registrarConsumo()`, `descontarStock(codigoArticulo, cantidad)`
- Gestión de Inventario y Almacén / Modelo / **Articulo**: sin operaciones
- Gestión de Usuarios y Seguridad / Controlador / **ControladorValidarRol**: `verificarPermiso()`, `validarRol(usuario, permiso)`
- Gestión de Usuarios y Seguridad / Modelo / **Gerente**: sin operaciones

### Relaciones del Modelo (sin multiplicidades en el diagrama)

- asociación Cita — Gerente
- asociación OrdenDeTrabajo — Gerente
- asociación navegable ActividadServicio -> Articulo
- composición: OrdenDeTrabajo compone a ActividadServicio (rombo lleno en OrdenDeTrabajo)
- composición: OrdenDeTrabajo compone a Diagnostico (rombo lleno en OrdenDeTrabajo)
- asociación navegable Vehiculo -> OrdenDeTrabajo
- asociación Cita — Vehiculo
- asociación Mecanico — OrdenDeTrabajo

### Dependencias (flechas punteadas)

- ControladorRegistrarOrdenTrabajo ..> ControladorAsignarMecanico
- ControladorRegistrarOrdenTrabajo ..> ControladorRegistrarVehiculo
- VistaSolicitarCita ..> ControladorSolicitarCita
- VistaGestionarCitasTecnicas ..> ControladorGestionarCitasTecnicas
- VistaRegistrarVehiculo ..> ControladorRegistrarVehiculo
- VistaRegistrarOrdenTrabajo ..> ControladorRegistrarOrdenTrabajo
- VistaAsignarMecanico ..> ControladorAsignarMecanico
- VistaConsultarAvanceServicio ..> ControladorConsultarAvanceServicio
- VistaConsultarHistorialVehiculo ..> ControladorConsultarHistorialVehiculo
- VistaConsultarOrdenesAsignadas ..> ControladorConsultarOrdenesAsignadas
- VistaRegistrarDiagnostico ..> ControladorRegistrarDiagnostico
- VistaRegistrarActividadServicio ..> ControladorRegistrarActividadServicio
- VistaActualizarAvanceServicio ..> ControladorActualizarAvanceServicio
- VistaCerrarOrdenTrabajo ..> ControladorCerrarOrdenTrabajo
- ControladorSolicitarCita ..> Vehiculo
- ControladorSolicitarCita ..> Cita
- ControladorGestionarCitasTecnicas ..> Cita
- ControladorRegistrarVehiculo ..> Vehiculo
- ControladorRegistrarOrdenTrabajo ..> Vehiculo
- ControladorRegistrarOrdenTrabajo ..> OrdenDeTrabajo
- ControladorAsignarMecanico ..> Mecanico
- ControladorAsignarMecanico ..> OrdenDeTrabajo
- ControladorConsultarAvanceServicio ..> Vehiculo
- ControladorConsultarAvanceServicio ..> OrdenDeTrabajo
- ControladorConsultarHistorialVehiculo ..> Vehiculo
- ControladorConsultarHistorialVehiculo ..> OrdenDeTrabajo
- ControladorConsultarHistorialVehiculo ..> Diagnostico
- ControladorConsultarHistorialVehiculo ..> ActividadServicio
- ControladorConsultarOrdenesAsignadas ..> Mecanico
- ControladorConsultarOrdenesAsignadas ..> OrdenDeTrabajo
- ControladorRegistrarDiagnostico ..> OrdenDeTrabajo
- ControladorRegistrarDiagnostico ..> Diagnostico
- ControladorRegistrarActividadServicio ..> OrdenDeTrabajo
- ControladorRegistrarActividadServicio ..> ActividadServicio
- ControladorActualizarAvanceServicio ..> OrdenDeTrabajo
- ControladorCerrarOrdenTrabajo ..> OrdenDeTrabajo
- ControladorRegistrarVehiculo ..> ControladorGestionarClientes
- ControladorSolicitarCita ..> ControladorGestionarClientes
- ControladorRegistrarActividadServicio ..> ControladorRegistrarUsoRepuesto
- ControladorSolicitarCita ..> ControladorValidarRol
- ControladorGestionarCitasTecnicas ..> ControladorValidarRol
- ControladorRegistrarVehiculo ..> ControladorValidarRol
- ControladorRegistrarOrdenTrabajo ..> ControladorValidarRol
- ControladorAsignarMecanico ..> ControladorValidarRol
- ControladorConsultarAvanceServicio ..> ControladorValidarRol
- ControladorConsultarHistorialVehiculo ..> ControladorValidarRol
- ControladorConsultarOrdenesAsignadas ..> ControladorValidarRol
- ControladorRegistrarDiagnostico ..> ControladorValidarRol
- ControladorRegistrarActividadServicio ..> ControladorValidarRol
- ControladorActualizarAvanceServicio ..> ControladorValidarRol
- ControladorCerrarOrdenTrabajo ..> ControladorValidarRol
- ControladorGestionarCitasTecnicas ..> ControladorNotificacionesServicio
- ControladorActualizarAvanceServicio ..> ControladorNotificacionesServicio

## ABA · Gestión de Proveedores y Abastecimiento (pestaña «ABA - Proveedores y Abastecimiento»)

### Vista

**VistaGestionarProveedores**
- Atributos: `txtRucProveedor`, `txtRazonSocial`, `txtContactoCorreo`
- Operaciones: `onGuardarProveedorClick()`, `onEliminarProveedorClick()`, `mostrarListadoProveedores()`

**VistaConsultarCatalogoProveedor**
- Atributos: `cmbProveedor`, `tablaCatalogoArticulos`
- Operaciones: `onSeleccionarProveedorClick()`, `mostrarCatalogoProveedor()`

**VistaSolicitarReposicion**
- Atributos: `cmbArticuloRequerido`, `txtCantidadSugerida`, `txtObservacionSolicitud`
- Operaciones: `onEnviarSolicitudClick()`, `mostrarConfirmacionSolicitud()`

**VistaEvaluarSolicitudReposicion**
- Atributos: `tablaSolicitudesPendientes`, `txtMotivoEvaluacion`
- Operaciones: `onAprobarSolicitudClick()`, `onRechazarSolicitudClick()`, `mostrarEstadoSolicitud()`

**VistaCrearPedidoReposicion**
- Atributos: `cmbProveedorDestinatario`, `cmbArticuloCatalogo`, `txtCantidadSolicitada`, `tablaLineasPedido`, `lblTotalPedido`
- Operaciones: `onAgregarArticuloClick()`, `onConfirmarEmitirPedidoClick()`, `mostrarResumenPedido()`, `mostrarAlertaPedido()`, `onSeleccionarProveedorClick()`, `mostrarCatalogo()`

**VistaRegistrarRecepcionPedido**
- Atributos: `txtCodigoPedido`, `tablaDetalleRecepcion`
- Operaciones: `onConfirmarRecepcionClick()`, `mostrarRecepcionRegistrada()`

**VistaResponderOrdenCompra**
- Atributos: `txtCodigoOrdenCompra`, `cmbEstadoRespuesta`, `txtObservacionProveedor`
- Operaciones: `onResponderOrdenClick()`, `mostrarConfirmacionRespuesta()`

**VistaInformarFechaEntrega**
- Atributos: `txtCodigoOrdenCompra`, `txtFechaEntregaEstimada`
- Operaciones: `onInformarFechaEntregaClick()`, `mostrarFechaRegistrada()`

**InBoundTemporizadorEntrega** «boundary»
- Atributos: `fechaVerificacion`, `pedidosVencidosDetectados`
- Operaciones: `recibirEventoVerificacionPlazo(fecha)`

**OutBoundNotificacionRetraso** «boundary»
- Atributos: `codigoPedidoRetrasado`, `diasRetraso`, `destinatarioAlerta`
- Operaciones: `notificarRetrasoEntrega(codigoPedido, dias)`

### Controlador

**ControladorGestionarProveedores**
- Atributos: `proveedor: Proveedor`, `validarRol: ControladorValidarRol`
- Operaciones: `guardarProveedor()`, `eliminarProveedor()`

**ControladorConsultarCatalogoProveedor**
- Atributos: `proveedor: Proveedor`, `consultarInventario: ControladorConsultarInventario`, `validarRol: ControladorValidarRol`
- Operaciones: `seleccionarProveedor()`, `obtenerCatalogo(proveedor)`

**ControladorSolicitarReposicion**
- Atributos: `solicitudReposicion: SolicitudReposicion`, `validarRol: ControladorValidarRol`
- Operaciones: `enviarSolicitud()`

**ControladorEvaluarSolicitudReposicion**
- Atributos: `solicitudReposicion: SolicitudReposicion`, `validarRol: ControladorValidarRol`
- Operaciones: `aprobarSolicitud()`, `rechazarSolicitud()`

**ControladorCrearPedidoReposicion**
- Atributos: `proveedor: Proveedor`, `pedidoReposicion: PedidoReposicion`, `lineaPedido: LineaPedido`, `consultarCatalogoProveedor: ControladorConsultarCatalogoProveedor`, `consultarInventario: ControladorConsultarInventario`, `validarRol: ControladorValidarRol`
- Operaciones: `agregarArticulo()`, `confirmarEmitirPedido()`, `seleccionarProveedor()`, `validarCantidad(cantidad)`

**ControladorRegistrarRecepcionPedido**
- Atributos: `pedidoReposicion: PedidoReposicion`, `lineaPedido: LineaPedido`, `ajustarStockFisico: ControladorAjustarStockFisico`, `validarRol: ControladorValidarRol`
- Operaciones: `confirmarRecepcion()`

**ControladorResponderOrdenCompra**
- Atributos: `pedidoReposicion: PedidoReposicion`, `validarRol: ControladorValidarRol`
- Operaciones: `responderOrden()`

**ControladorInformarFechaEntrega**
- Atributos: `pedidoReposicion: PedidoReposicion`, `responderOrdenCompra: ControladorResponderOrdenCompra`, `validarRol: ControladorValidarRol`
- Operaciones: `informarFechaEntrega()`

**ControladorNotificarRetrasoEntrega**
- Atributos: `pedidoReposicion: PedidoReposicion`, `notificacionRetraso: OutBoundNotificacionRetraso`
- Operaciones: `verificarPlazos(fecha)`, `notificarRetraso(codigoPedido)`

### Modelo

**Proveedor**
- Atributos: `ruc: String`, `razonSocial: String`, `correoContacto: String`, `telefono: String`, `activo: boolean`
- Operaciones: —

**PedidoReposicion**
- Atributos: `codigoPedido: String`, `fechaEmision: Date`, `fechaEntregaEstimada: Date`, `estado: String`, `total: decimal`
- Operaciones: `calcularTotal()`, `tieneLineas()`, `emitir()`, `guardar()`

**LineaPedido**
- Atributos: `codigoArticulo: String`, `cantidad: int`, `precioUnitario: decimal`, `subtotal: decimal`
- Operaciones: `sumarCantidad(cantidad)`

**SolicitudReposicion**
- Atributos: `idSolicitud: int`, `codigoArticulo: String`, `cantidadSugerida: int`, `fechaSolicitud: Date`, `estado: String`, `observacion: String`
- Operaciones: —

### Paquetes externos usados (se implementan en su módulo dueño)

- Gestión de Inventario y Almacén / Controlador / **ControladorConsultarInventario**: `filtrarInventario()`, `consultarDisponibilidad(codigoArticulo)`
- Gestión de Inventario y Almacén / Controlador / **ControladorAjustarStockFisico**: `confirmarAjuste()`, `incrementarStock(codigoArticulo, cantidad)`
- Gestión de Inventario y Almacén / Modelo / **Articulo**: sin operaciones
- Gestión de Usuarios y Seguridad / Controlador / **ControladorValidarRol**: `verificarPermiso()`, `validarRol(usuario, permiso)`

### Relaciones del Modelo (sin multiplicidades en el diagrama)

- asociación navegable Proveedor -> Articulo
- asociación navegable LineaPedido -> Articulo
- composición: PedidoReposicion compone a LineaPedido (rombo lleno en PedidoReposicion)
- asociación SolicitudReposicion — PedidoReposicion
- asociación Proveedor — PedidoReposicion

### Dependencias (flechas punteadas)

- ControladorCrearPedidoReposicion ..> ControladorConsultarCatalogoProveedor
- ControladorInformarFechaEntrega ..> ControladorResponderOrdenCompra
- VistaGestionarProveedores ..> ControladorGestionarProveedores
- VistaConsultarCatalogoProveedor ..> ControladorConsultarCatalogoProveedor
- VistaSolicitarReposicion ..> ControladorSolicitarReposicion
- VistaEvaluarSolicitudReposicion ..> ControladorEvaluarSolicitudReposicion
- VistaCrearPedidoReposicion ..> ControladorCrearPedidoReposicion
- VistaRegistrarRecepcionPedido ..> ControladorRegistrarRecepcionPedido
- VistaResponderOrdenCompra ..> ControladorResponderOrdenCompra
- VistaInformarFechaEntrega ..> ControladorInformarFechaEntrega
- InBoundTemporizadorEntrega ..> ControladorNotificarRetrasoEntrega
- ControladorNotificarRetrasoEntrega ..> OutBoundNotificacionRetraso
- ControladorGestionarProveedores ..> Proveedor
- ControladorConsultarCatalogoProveedor ..> Proveedor
- ControladorSolicitarReposicion ..> SolicitudReposicion
- ControladorEvaluarSolicitudReposicion ..> SolicitudReposicion
- ControladorCrearPedidoReposicion ..> Proveedor
- ControladorCrearPedidoReposicion ..> PedidoReposicion
- ControladorCrearPedidoReposicion ..> LineaPedido
- ControladorRegistrarRecepcionPedido ..> PedidoReposicion
- ControladorRegistrarRecepcionPedido ..> LineaPedido
- ControladorResponderOrdenCompra ..> PedidoReposicion
- ControladorInformarFechaEntrega ..> PedidoReposicion
- ControladorNotificarRetrasoEntrega ..> PedidoReposicion
- ControladorConsultarCatalogoProveedor ..> ControladorConsultarInventario
- ControladorCrearPedidoReposicion ..> ControladorConsultarInventario
- ControladorRegistrarRecepcionPedido ..> ControladorAjustarStockFisico
- ControladorGestionarProveedores ..> ControladorValidarRol
- ControladorConsultarCatalogoProveedor ..> ControladorValidarRol
- ControladorSolicitarReposicion ..> ControladorValidarRol
- ControladorEvaluarSolicitudReposicion ..> ControladorValidarRol
- ControladorCrearPedidoReposicion ..> ControladorValidarRol
- ControladorRegistrarRecepcionPedido ..> ControladorValidarRol
- ControladorResponderOrdenCompra ..> ControladorValidarRol
- ControladorInformarFechaEntrega ..> ControladorValidarRol

## FIN · Gestión de Facturación y Contabilidad (pestaña «FIN - Facturación y Contabilidad»)

### Vista

**VistaEmitirFacturaInterna**
- Atributos: `tablaOrdenesPendientes`, `txtCodigoOrdenSeleccionada`, `lblTotalComprobante`
- Operaciones: `onSolicitarOrdenesPendientesClick()`, `onSeleccionarOrdenClick()`, `onEmitirComprobanteClick()`, `mostrarComprobanteEmitido()`, `mostrarAlertaFacturacion()`, `mostrarOrdenesPendientes()`

**VistaGenerarCargoServicio**
- Atributos: `txtCodigoOrden`, `txtConceptoServicio`, `lblMontoServicio`
- Operaciones: `onCalcularCargoServicioClick()`, `mostrarCargoServicio()`

**VistaGenerarCargoRepuesto**
- Atributos: `txtCodigoOrden`, `tablaRepuestosConsumidos`, `lblMontoRepuestos`
- Operaciones: `onCalcularCargoRepuestoClick()`, `mostrarCargoRepuestos()`

**VistaConsultarCargos**
- Atributos: `txtCodigoOrden`, `tablaCargosOrden`
- Operaciones: `onConsultarCargosClick()`, `mostrarListadoCargos()`

**VistaRegistrarPago**
- Atributos: `txtNumeroComprobante`, `txtMontoPagado`, `cmbMetodoPago`
- Operaciones: `onRegistrarPagoClick()`, `mostrarConfirmacionPago()`

**VistaConsultarTransacciones**
- Atributos: `txtFechaInicio`, `txtFechaFin`, `tablaTransacciones`
- Operaciones: `onFiltrarTransaccionesClick()`, `mostrarTransacciones()`

**VistaAnularComprobante**
- Atributos: `txtNumeroComprobante`, `txtMotivoAnulacion`
- Operaciones: `onAnularComprobanteClick()`, `mostrarComprobanteAnulado()`

**VistaConsultarComprobantes**
- Atributos: `txtFiltroClienteOEstado`, `tablaComprobantes`
- Operaciones: `onConsultarComprobantesClick()`, `mostrarListadoComprobantes()`

**OutBoundFacturacionElectronica** «boundary»
- Atributos: `datosComprobante`, `firmaElectronica`, `motivoAnulacion`
- Operaciones: `enviarComprobanteElectronico(comprobante)`, `enviarAnulacionElectronica(numeroComprobante, motivo)`

**InBoundFacturacionElectronica** «boundary»
- Atributos: `numeroAutorizacion`, `estadoAutorizacion`, `fechaAutorizacion`
- Operaciones: `recibirNotificacionAutorizacion(numeroComprobante, estado)`, `recibirResultadoAutorizacion(numeroAutorizacion)`

### Controlador

**ControladorEmitirFacturaInterna**
- Atributos: `comprobante: Comprobante`, `cargo: Cargo`, `facturacionElectronica: OutBoundFacturacionElectronica`, `generarCargoServicio: ControladorGenerarCargoServicio`, `generarCargoRepuesto: ControladorGenerarCargoRepuesto`, `consultarAvanceServicio: ControladorConsultarAvanceServicio`, `consultarHistorialVehiculo: ControladorConsultarHistorialVehiculo`, `gestionarClientes: ControladorGestionarClientes`, `validarRol: ControladorValidarRol`, `auditoria: ControladorAuditoria`, `notificacionesServicio: ControladorNotificacionesServicio`
- Operaciones: `solicitarOrdenesPendientes()`, `seleccionarOrden()`, `emitirComprobante()`, `procesarAutorizacion(numeroAutorizacion)`, `generarPdf(comprobante)`

**ControladorGenerarCargoServicio**
- Atributos: `cargo: Cargo`, `validarRol: ControladorValidarRol`, `consultarHistorialVehiculo: ControladorConsultarHistorialVehiculo`
- Operaciones: `calcularCargoServicio()`, `generarCargoServicio(codigoOrden)`

**ControladorGenerarCargoRepuesto**
- Atributos: `cargo: Cargo`, `validarRol: ControladorValidarRol`, `consultarHistorialVehiculo: ControladorConsultarHistorialVehiculo`
- Operaciones: `calcularCargoRepuesto()`, `generarCargoRepuesto(codigoOrden)`

**ControladorConsultarCargos**
- Atributos: `cargo: Cargo`, `validarRol: ControladorValidarRol`
- Operaciones: `consultarCargos()`

**ControladorRegistrarPago**
- Atributos: `comprobante: Comprobante`, `pago: Pago`, `transaccionTerminal: TransaccionTerminal`, `validarRol: ControladorValidarRol`, `auditoria: ControladorAuditoria`
- Operaciones: `registrarPago()`

**ControladorConsultarTransacciones**
- Atributos: `pago: Pago`, `comprobante: Comprobante`, `transaccionTerminal: TransaccionTerminal`, `validarRol: ControladorValidarRol`
- Operaciones: `filtrarTransacciones()`

**ControladorAnularComprobante**
- Atributos: `comprobante: Comprobante`, `facturacionElectronica: OutBoundFacturacionElectronica`, `consultarComprobantes: ControladorConsultarComprobantes`, `validarRol: ControladorValidarRol`, `auditoria: ControladorAuditoria`
- Operaciones: `anularComprobante()`, `procesarResultadoAnulacion(numero)`

**ControladorConsultarComprobantes**
- Atributos: `comprobante: Comprobante`, `gestionarClientes: ControladorGestionarClientes`, `validarRol: ControladorValidarRol`
- Operaciones: `consultarComprobantes()`, `obtenerComprobante(numero)`

### Modelo

**Comprobante**
- Atributos: `numeroComprobante: String`, `fechaEmision: Date`, `total: decimal`, `estado: String`, `numeroAutorizacion: String`, `motivoAnulacion: String`, `codigoOrden: String`, `cedulaCliente: String`
- Operaciones: `obtenerOrdenesFacturadas()`, `consolidarCargos(cargos)`, `guardar()`

**Cargo**
- Atributos: `idCargo: int`, `tipo: String`, `concepto: String`, `monto: decimal`, `codigoOrden: String`
- Operaciones: —

**Pago**
- Atributos: `idPago: int`, `monto: decimal`, `metodoPago: String`, `fechaPago: Date`
- Operaciones: —

**TransaccionTerminal**
- Atributos: `codigoAutorizacion: String`, `resultado: String`, `monto: decimal`, `fechaHora: Date`
- Operaciones: —

### Paquetes externos usados (se implementan en su módulo dueño)

- Gestión de Vehículos y Servicio Técnico / Controlador / **ControladorConsultarAvanceServicio**: `consultarAvance()`, `obtenerAvance(codigoOrden)`, `listarOrdenes()`
- Gestión de Vehículos y Servicio Técnico / Controlador / **ControladorConsultarHistorialVehiculo**: `consultarHistorial()`, `obtenerHistorial(placa)`, `obtenerActividadesYRepuestos(codigoOrden)`
- Gestión de Vehículos y Servicio Técnico / Modelo / **OrdenDeTrabajo**: sin operaciones
- Gestión de Clientes / Controlador / **ControladorGestionarClientes**: `guardarDatosCliente()`, `obtenerCliente(cedulaRuc)`
- Gestión de Clientes / Controlador / **ControladorNotificacionesServicio**: `consultarNotificaciones()`, `registrarNotificacion(cedulaCliente, mensaje)`
- Gestión de Usuarios y Seguridad / Controlador / **ControladorValidarRol**: `verificarPermiso()`, `validarRol(usuario, permiso)`
- Gestión de Usuarios y Seguridad / Controlador / **ControladorAuditoria**: `filtrarAuditoria()`, `registrarAccion(usuario, accion)`

### Relaciones del Modelo (sin multiplicidades en el diagrama)

- asociación navegable OrdenDeTrabajo -> Cargo
- agregación: Comprobante agrega a Cargo (rombo vacío en Comprobante)
- composición: Comprobante compone a Pago (rombo lleno en Comprobante)
- asociación navegable Pago -> TransaccionTerminal

### Dependencias (flechas punteadas)

- ControladorEmitirFacturaInterna ..> ControladorGenerarCargoServicio
- ControladorEmitirFacturaInterna ..> ControladorGenerarCargoRepuesto
- ControladorAnularComprobante ..> ControladorConsultarComprobantes
- VistaEmitirFacturaInterna ..> ControladorEmitirFacturaInterna
- VistaGenerarCargoServicio ..> ControladorGenerarCargoServicio
- VistaGenerarCargoRepuesto ..> ControladorGenerarCargoRepuesto
- VistaConsultarCargos ..> ControladorConsultarCargos
- VistaRegistrarPago ..> ControladorRegistrarPago
- VistaConsultarTransacciones ..> ControladorConsultarTransacciones
- VistaAnularComprobante ..> ControladorAnularComprobante
- VistaConsultarComprobantes ..> ControladorConsultarComprobantes
- ControladorEmitirFacturaInterna ..> Comprobante
- ControladorEmitirFacturaInterna ..> Cargo
- ControladorGenerarCargoServicio ..> Cargo
- ControladorGenerarCargoRepuesto ..> Cargo
- ControladorConsultarCargos ..> Cargo
- ControladorRegistrarPago ..> Comprobante
- ControladorRegistrarPago ..> Pago
- ControladorConsultarTransacciones ..> Pago
- ControladorConsultarTransacciones ..> Comprobante
- ControladorAnularComprobante ..> Comprobante
- ControladorConsultarComprobantes ..> Comprobante
- ControladorEmitirFacturaInterna ..> ControladorConsultarAvanceServicio
- ControladorEmitirFacturaInterna ..> ControladorConsultarHistorialVehiculo
- ControladorEmitirFacturaInterna ..> ControladorGestionarClientes
- ControladorConsultarComprobantes ..> ControladorGestionarClientes
- ControladorEmitirFacturaInterna ..> ControladorValidarRol
- ControladorGenerarCargoServicio ..> ControladorValidarRol
- ControladorGenerarCargoRepuesto ..> ControladorValidarRol
- ControladorConsultarCargos ..> ControladorValidarRol
- ControladorRegistrarPago ..> ControladorValidarRol
- ControladorConsultarTransacciones ..> ControladorValidarRol
- ControladorAnularComprobante ..> ControladorValidarRol
- ControladorConsultarComprobantes ..> ControladorValidarRol
- ControladorEmitirFacturaInterna ..> OutBoundFacturacionElectronica
- ControladorAnularComprobante ..> OutBoundFacturacionElectronica
- InBoundFacturacionElectronica ..> ControladorEmitirFacturaInterna
- InBoundFacturacionElectronica ..> ControladorAnularComprobante
- ControladorRegistrarPago ..> TransaccionTerminal
- ControladorConsultarTransacciones ..> TransaccionTerminal
- ControladorEmitirFacturaInterna ..> ControladorAuditoria
- ControladorRegistrarPago ..> ControladorAuditoria
- ControladorAnularComprobante ..> ControladorAuditoria
- ControladorEmitirFacturaInterna ..> ControladorNotificacionesServicio
- ControladorGenerarCargoServicio ..> ControladorConsultarHistorialVehiculo
- ControladorGenerarCargoRepuesto ..> ControladorConsultarHistorialVehiculo

## CLI · Gestión de Clientes (pestaña «CLI - Clientes»)

### Vista

**VistaRegistrarCuentaCliente**
- Atributos: `txtCedulaRuc`, `txtNombresCompletos`, `txtCorreoElectronico`, `txtContrasenaCuenta`
- Operaciones: `onRegistrarCuentaClick()`, `mostrarConfirmacionCuenta()`

**VistaGestionarDatosClientes**
- Atributos: `txtBusquedaCliente`, `txtTelefono`, `txtDireccion`, `txtCorreoElectronico`
- Operaciones: `onGuardarDatosClienteClick()`, `mostrarFichaCliente()`

**VistaRegistrarSolicitudReclamo**
- Atributos: `cmbTipoRegistro`, `txtAsunto`, `txtDescripcionDetalle`
- Operaciones: `onEnviarSolicitudReclamoClick()`, `mostrarConfirmacionRegistro()`

**VistaNotificacionesServicio**
- Atributos: `tablaNotificacionesCliente`, `lblEstadoNotificacion`
- Operaciones: `onConsultarNotificacionesClick()`, `mostrarNotificacionesServicio()`

**VistaGestionarSolicitudesReclamos**
- Atributos: `tablaSolicitudesPendientes`, `cmbEstadoResolucion`, `txtRespuestaGerencia`
- Operaciones: `onAtenderSolicitudClick()`, `mostrarListadoSolicitudes()`

### Controlador

**ControladorRegistrarCuentaCliente**
- Atributos: `cliente: Cliente`, `cuentaCliente: CuentaCliente`, `gestionarClientes: ControladorGestionarClientes`, `validarRol: ControladorValidarRol`
- Operaciones: `registrarCuenta()`

**ControladorGestionarClientes**
- Atributos: `cliente: Cliente`, `validarRol: ControladorValidarRol`
- Operaciones: `guardarDatosCliente()`, `obtenerCliente(cedulaRuc)`

**ControladorRegistrarSolicitudReclamo**
- Atributos: `cliente: Cliente`, `solicitudReclamo: SolicitudReclamo`, `validarRol: ControladorValidarRol`
- Operaciones: `enviarSolicitudReclamo()`

**ControladorNotificacionesServicio**
- Atributos: `cliente: Cliente`, `notificacionServicio: NotificacionServicio`, `validarRol: ControladorValidarRol`
- Operaciones: `consultarNotificaciones()`, `registrarNotificacion(cedulaCliente, mensaje)`

**ControladorGestionarSolicitudesReclamos**
- Atributos: `solicitudReclamo: SolicitudReclamo`, `notificacionServicio: NotificacionServicio`, `validarRol: ControladorValidarRol`
- Operaciones: `atenderSolicitud()`

### Modelo

**Cliente**
- Atributos: `cedulaRuc: String`, `nombresCompletos: String`, `telefono: String`, `direccion: String`, `correo: String`
- Operaciones: —

**CuentaCliente**
- Atributos: `correo: String`, `contrasenaCifrada: String`, `fechaRegistro: Date`, `activa: boolean`
- Operaciones: —

**SolicitudReclamo**
- Atributos: `idSolicitud: int`, `tipo: String`, `asunto: String`, `descripcion: String`, `estado: String`, `respuesta: String`
- Operaciones: —

**NotificacionServicio**
- Atributos: `idNotificacion: int`, `mensaje: String`, `fechaEnvio: Date`, `leida: boolean`
- Operaciones: —

### Paquetes externos usados (se implementan en su módulo dueño)

- Gestión de Usuarios y Seguridad / Controlador / **ControladorValidarRol**: `verificarPermiso()`, `validarRol(usuario, permiso)`

### Relaciones del Modelo (sin multiplicidades en el diagrama)

- composición: Cliente compone a CuentaCliente (rombo lleno en Cliente)
- agregación: Cliente agrega a SolicitudReclamo (rombo vacío en Cliente)
- agregación: Cliente agrega a NotificacionServicio (rombo vacío en Cliente)

### Dependencias (flechas punteadas)

- ControladorRegistrarCuentaCliente ..> ControladorGestionarClientes
- VistaRegistrarCuentaCliente ..> ControladorRegistrarCuentaCliente
- VistaGestionarDatosClientes ..> ControladorGestionarClientes
- VistaRegistrarSolicitudReclamo ..> ControladorRegistrarSolicitudReclamo
- VistaNotificacionesServicio ..> ControladorNotificacionesServicio
- VistaGestionarSolicitudesReclamos ..> ControladorGestionarSolicitudesReclamos
- ControladorRegistrarCuentaCliente ..> Cliente
- ControladorRegistrarCuentaCliente ..> CuentaCliente
- ControladorGestionarClientes ..> Cliente
- ControladorRegistrarSolicitudReclamo ..> Cliente
- ControladorRegistrarSolicitudReclamo ..> SolicitudReclamo
- ControladorNotificacionesServicio ..> Cliente
- ControladorNotificacionesServicio ..> NotificacionServicio
- ControladorGestionarSolicitudesReclamos ..> SolicitudReclamo
- ControladorGestionarSolicitudesReclamos ..> NotificacionServicio
- ControladorRegistrarCuentaCliente ..> ControladorValidarRol
- ControladorGestionarClientes ..> ControladorValidarRol
- ControladorRegistrarSolicitudReclamo ..> ControladorValidarRol
- ControladorNotificacionesServicio ..> ControladorValidarRol
- ControladorGestionarSolicitudesReclamos ..> ControladorValidarRol

## SEG · Gestión de Usuarios y Seguridad (pestaña «SEG - Usuarios y Seguridad»)

### Vista

**VistaIniciarSesion**
- Atributos: `txtNombreUsuario`, `txtContrasena`, `lblMensajeAcceso`
- Operaciones: `onIniciarSesionClick()`, `mostrarErrorAutenticacion()`

**VistaValidarCredencialesRol**
- Atributos: `lblUsuarioAutenticado`, `lblRolVerificado`
- Operaciones: `onVerificarPermisoClick()`, `mostrarResultadoValidacion()`

**VistaCerrarSesion**
- Atributos: `lblUsuarioActual`
- Operaciones: `onCerrarSesionClick()`, `mostrarSesionCerrada()`

**VistaPerfilContrasena**
- Atributos: `txtNombreMostrar`, `txtContrasenaActual`, `txtContrasenaNueva`
- Operaciones: `onActualizarPerfilClick()`, `onCambiarContrasenaClick()`, `mostrarConfirmacionPerfil()`

**VistaGestionarCuentasUsuario**
- Atributos: `txtNombreUsuario`, `txtCorreoUsuario`, `chkCuentaActiva`
- Operaciones: `onGuardarUsuarioClick()`, `mostrarListadoUsuarios()`

**VistaAsignarRolesPermisos**
- Atributos: `cmbUsuarioSeleccionado`, `cmbRolAsignado`, `tablaPermisosRol`
- Operaciones: `onAsignarRolPermisosClick()`, `mostrarPermisosAsignados()`

**VistaConsultarAuditoria**
- Atributos: `txtFiltroUsuario`, `txtFechaConsulta`, `tablaRegistroAuditoria`
- Operaciones: `onFiltrarAuditoriaClick()`, `mostrarRegistrosAuditoria()`

### Controlador

**ControladorIniciarSesion**
- Atributos: `usuario: Usuario`, `sesion: Sesion`, `validarRol: ControladorValidarRol`, `auditoria: ControladorAuditoria`
- Operaciones: `iniciarSesion()`

**ControladorValidarRol**
- Atributos: `usuario: Usuario`, `rol: Rol`, `permiso: Permiso`
- Operaciones: `verificarPermiso()`, `validarRol(usuario, permiso)`

**ControladorCerrarSesion**
- Atributos: `sesion: Sesion`, `auditoria: ControladorAuditoria`
- Operaciones: `cerrarSesion()`

**ControladorPerfilContrasena**
- Atributos: `usuario: Usuario`
- Operaciones: `actualizarPerfil()`, `cambiarContrasena()`

**ControladorGestionarCuentasUsuario**
- Atributos: `usuario: Usuario`, `asignarRolesPermisos: ControladorAsignarRolesPermisos`, `auditoria: ControladorAuditoria`
- Operaciones: `guardarUsuario()`

**ControladorAsignarRolesPermisos**
- Atributos: `usuario: Usuario`, `rol: Rol`, `permiso: Permiso`
- Operaciones: `asignarRolPermisos()`, `asignarRolInicial(usuario)`

**ControladorAuditoria**
- Atributos: `registroAuditoria: RegistroAuditoria`
- Operaciones: `filtrarAuditoria()`, `registrarAccion(usuario, accion)`

### Modelo

**Usuario**
- Atributos: `idUsuario: int`, `nombreUsuario: String`, `correo: String`, `contrasenaCifrada: String`, `activo: boolean`
- Operaciones: —

**Rol**
- Atributos: `idRol: int`, `nombre: String`, `descripcion: String`
- Operaciones: —

**Permiso**
- Atributos: `idPermiso: int`, `nombre: String`, `descripcion: String`
- Operaciones: —

**Sesion**
- Atributos: `idSesion: int`, `token: String`, `fechaInicio: Date`, `fechaExpiracion: Date`
- Operaciones: —

**RegistroAuditoria**
- Atributos: `idRegistro: int`, `accion: String`, `fechaHora: Date`, `detalle: String`
- Operaciones: —

**Gerente**
- Atributos: `areaResponsable: String`
- Operaciones: —

### Relaciones del Modelo (sin multiplicidades en el diagrama)

- agregación: Rol agrega a Permiso (rombo vacío en Rol)
- asociación Rol — Usuario
- composición: Usuario compone a Sesion (rombo lleno en Usuario)
- asociación RegistroAuditoria — Usuario
- herencia (generalización): Gerente es subclase de Usuario

### Dependencias (flechas punteadas)

- ControladorIniciarSesion ..> ControladorValidarRol
- ControladorIniciarSesion ..> ControladorAuditoria
- ControladorCerrarSesion ..> ControladorAuditoria
- ControladorGestionarCuentasUsuario ..> ControladorAsignarRolesPermisos
- ControladorGestionarCuentasUsuario ..> ControladorAuditoria
- VistaIniciarSesion ..> ControladorIniciarSesion
- VistaValidarCredencialesRol ..> ControladorValidarRol
- VistaCerrarSesion ..> ControladorCerrarSesion
- VistaPerfilContrasena ..> ControladorPerfilContrasena
- VistaGestionarCuentasUsuario ..> ControladorGestionarCuentasUsuario
- VistaAsignarRolesPermisos ..> ControladorAsignarRolesPermisos
- VistaConsultarAuditoria ..> ControladorAuditoria
- ControladorIniciarSesion ..> Usuario
- ControladorIniciarSesion ..> Sesion
- ControladorValidarRol ..> Usuario
- ControladorValidarRol ..> Rol
- ControladorValidarRol ..> Permiso
- ControladorCerrarSesion ..> Sesion
- ControladorPerfilContrasena ..> Usuario
- ControladorGestionarCuentasUsuario ..> Usuario
- ControladorAsignarRolesPermisos ..> Usuario
- ControladorAsignarRolesPermisos ..> Rol
- ControladorAsignarRolesPermisos ..> Permiso
- ControladorAuditoria ..> RegistroAuditoria

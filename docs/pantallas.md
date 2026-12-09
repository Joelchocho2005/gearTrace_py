# Pantallas diseñadas (Penpot) y su relación con las clases Vista

Diseños en Penpot (enlace de solo lectura): https://design.penpot.app/#/view?file-id=eefcddd4-c46e-813b-8009-0d5f2f05b91c&share-id=c2f43734-aeaf-402c-88a3-64e6f76a9430
Exporta cada marco como PNG a `docs/pantallas/` con el nombre del marco (por ejemplo `VistaLocalizarArticulo-1.png`). Las capas de Penpot llevan los nombres de los atributos.

Todas las pantallas: escritorio 1280×800 o 1440×900, barra lateral oscura con la navegación por módulo, colores de `estilo-visual.md`. Cada estado de la lista es una figura del DDS y debe poder reproducirse.

## CU-INV-07 · VistaLocalizarArticulo (6 estados)
| Elemento | Atributo u operación | Dato de dominio |
|---|---|---|
| Campo «Término de búsqueda» | `txtTerminoBusqueda` | Articulo.nombre o Articulo.codigo |
| Botón «Localizar» | `onLocalizarArticuloClick()` | ControladorLocalizarArticulo (Articulo.consultarCoincidencias) |
| Tarjeta «Ubicación exacta» | `lblUbicacionCaja` | Caja.estante y Caja.codigoCaja |
| Tarjeta «Stock disponible» | `lblStockDisponible` | Articulo.stockActual y stockMinimo |
| Aviso «Inventario crítico» | `mostrarUbicacionExacta()` | Articulo.esStockBajo() |
| Indicador de posición LED | `mostrarUbicacionExacta()` | IndicadorLED.indiceLed |
| Mensajes de aviso y error | `mostrarMensaje(texto)` | resultado del controlador |
Estados: 1 inicial (barra superior indica si la Raspberry está conectada) · 2 ubicación mostrada · 3 ALT 3.2 stock bajo · 4 EX 4.1 luz sin respuesta · 5 EX 3.1 no encontrado · 6 EX 2.1 consulta vacía.

## CU-SER-04 · VistaRegistrarOrdenTrabajo (8 estados)
| Elemento | Atributo u operación | Dato de dominio |
|---|---|---|
| Campo «Placa del vehículo» | `txtPlacaVehiculo` | Vehiculo.placa |
| Botón «Buscar placa» | `onBuscarPlacaClick()` | buscarPlaca(): Vehiculo.consultarPorPlaca, OrdenDeTrabajo.consultarOrdenActiva |
| Datos del vehículo | `mostrarDatosVehiculoYMecanicos()` | marca, modelo, anio, cedulaPropietario; OrdenDeTrabajo.consultarUltimoKilometraje |
| Lista «Mecánico disponible» | `cmbMecanicoDisponible` | Mecanico.nombre y especialidad (consultarDisponibles) |
| Campo «Kilometraje (km)» | `txtKilometraje` | OrdenDeTrabajo.kilometraje |
| Campo «Motivo de ingreso» | `txtMotivoIngreso` | OrdenDeTrabajo.motivoIngreso |
| Botón «Confirmar orden» | `onConfirmarOrdenClick()` | confirmarOrden(), validarDatosOrden(), generarCodigoOrden() |
| Ficha de la orden creada | `mostrarFichaOrdenCreada()` | codigoOrden, fechaIngreso, kilometraje, motivoIngreso, estado |
| Mensajes de aviso | `mostrarAlertaOrden()` | resultado de buscarPlaca() y validarDatosOrden() |
Estados: 1 inicial (campos de la orden bloqueados) · 2 datos y mecánicos · 3 ficha creada «En Diagnóstico» · 4 ALT 2.1 placa no registrada · 5 EX 3.1 orden activa · 6 EX 4.1 sin mecánicos · 7 ALT 7.1 datos incompletos · 8 ALT 7.2 kilometraje menor (segunda pulsación confirma).

## CU-ABA-05 · VistaCrearPedidoReposicion (7 estados)
| Elemento | Atributo u operación | Dato de dominio |
|---|---|---|
| Lista «Proveedor» | `cmbProveedorDestinatario` | Proveedor.razonSocial (activos) |
| Botón «Ver catálogo» | `onSeleccionarProveedorClick()` | seleccionarProveedor() crea el PedidoReposicion |
| Lista «Artículo del catálogo» | `cmbArticuloCatalogo`, `mostrarCatalogo()` | catálogo del proveedor (ControladorConsultarCatalogoProveedor) |
| Campo «Cantidad» | `txtCantidadSolicitada` | LineaPedido.cantidad, validarCantidad(cantidad) |
| Botón «Agregar al pedido» | `onAgregarArticuloClick()` | agregarArticulo(); LineaPedido.sumarCantidad |
| Tabla «Detalle del pedido» | `tablaLineasPedido` | codigoArticulo, cantidad, precioUnitario, subtotal |
| Texto «Total» | `lblTotalPedido` | PedidoReposicion.total (calcularTotal) |
| Botón «Confirmar y emitir pedido» | `onConfirmarEmitirPedidoClick()` | confirmarEmitirPedido(): tieneLineas, emitir, guardar |
| Resumen del pedido emitido | `mostrarResumenPedido()` | codigoPedido, fechaEmision, estado, total |
| Mensajes de aviso | `mostrarAlertaPedido()` | validarCantidad, tieneLineas, guardar |
Estados: 1 proveedor y catálogo · 2 líneas agregadas · 3 pedido emitido «Generado» · 4 ALT 3.1 cantidad inválida · 5 ALT 3.2 duplicado (línea resaltada) · 6 EX 5.1 sin líneas · 7 EX 7.1 error de BD (datos se mantienen).

## CU-FIN-01 · VistaEmitirFacturaInterna (5 estados)
| Elemento | Atributo u operación | Dato de dominio |
|---|---|---|
| Tabla «Órdenes pendientes de facturar» | `tablaOrdenesPendientes`, `mostrarOrdenesPendientes()` | OT (código, cliente, placa, fecha de conclusión, estado) sin comprobante |
| Botón «Actualizar» | `onSolicitarOrdenesPendientesClick()` | solicitarOrdenesPendientes() |
| Clic en una fila | `onSeleccionarOrdenClick()` | seleccionarOrden() |
| Campo «Código de la orden» | `txtCodigoOrdenSeleccionada` | Comprobante.codigoOrden |
| Botón «Emitir factura» | `onEmitirComprobanteClick()` | emitirComprobante(), consolidarCargos(cargos) |
| Factura emitida y tabla de cargos | `mostrarComprobanteEmitido()` | numeroComprobante, fechaEmision, cedulaCliente; Cargo.tipo, concepto, monto |
| Texto «Total» | `lblTotalComprobante` | Comprobante.total |
| Botón «Descargar PDF» | (sin operación en la Vista) | generarPdf(comprobante) |
| Mensaje de error ALT 4.1 | `mostrarAlertaFacturacion()` | OT no «Concluido» |
| Aviso sin repuestos ALT 6.1 | parte de `mostrarComprobanteEmitido()` | sin Cargo «Repuesto» |
Estados: 1 lista, botón Emitir deshabilitado · 2 orden seleccionada (fila resaltada) · 3 comprobante emitido · 4 ALT 4.1 · 5 ALT 6.1.

## Otras pantallas necesarias (sin diseño en Penpot)
Inicio de sesión (`VistaIniciarSesion`: `txtNombreUsuario`, `txtContrasena`, `lblMensajeAcceso`) y cierre (`VistaCerrarSesion`). El resto de Vistas de los módulos siguen el mismo estilo y sus atributos del catálogo. El prototipo de baja fidelidad de la ERS está desplegado en https://gear-trace.vercel.app (usa la paleta antigua v1.0: tomar de él solo la distribución, no los colores).

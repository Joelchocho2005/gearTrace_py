# Diagramas de secuencia de alto nivel (pestaña «D-Secuencia alto nivel» del draw.io oficial)

Cada flecha es una operación de la clase destino. El Controlador orquesta. `«create»` = se crea la entidad. Los marcos alt/opt corresponden a los flujos alternativos (ALT) y excepciones (EX) de la ERS (ver `casos-de-uso.md`). Estas secuencias muestran solo las clases principales; el diagrama de clases puede tener colaboradores adicionales (por ejemplo `validarRol`, `auditoria`) que también deben usarse según la ERS.

## CU-INV-07 Localizar artículo, escenario web (Joel Chocho)

Líneas de vida: Mecánico, VistaLocalizarArticulo, ControladorLocalizarArticulo, Articulo, Caja, IndicadorLED, «boundary» OutBoundTiraLed, «dispositivo» Raspberry Pi 4 + Tira LED.

1. Mecánico → VistaLocalizarArticulo: `onLocalizarArticuloClick()`
2. VistaLocalizarArticulo → ControladorLocalizarArticulo: `localizarArticulo()`
3. ControladorLocalizarArticulo → Articulo: `consultarCoincidencias(criterio)`
   - **alt [EX 3.1: Artículo no encontrado]**
4. ControladorLocalizarArticulo → VistaLocalizarArticulo: `mostrarMensaje(texto)`
   - **[Artículo encontrado]**
5. ControladorLocalizarArticulo → Caja: `consultarPorArticulo(codigoArticulo)`
6. ControladorLocalizarArticulo → Articulo: `esStockBajo()`
7. ControladorLocalizarArticulo → IndicadorLED: `consultarPorCaja(codigoCaja)`
8. ControladorLocalizarArticulo → OutBoundTiraLed: `enviarEncendidoLed(indice, color)`
9. OutBoundTiraLed → dispositivo: `POST /led` (mensaje físico)
10. ControladorLocalizarArticulo → VistaLocalizarArticulo: `mostrarUbicacionExacta()`
    - **opt [ALT 3.2 stock bajo / EX 4.1 LED sin respuesta en 2 s]**
11. ControladorLocalizarArticulo → VistaLocalizarArticulo: `mostrarMensaje(texto)`

Además (ERS paso 4): registrar el evento en auditoría con `ControladorAuditoria.registrarAccion(usuario, accion)`; el controlador tiene los atributos `buscarArticulo`, `activarIndicadorLed`, `validarRol` y `auditoria`.

## CU-INV-07 Localizar artículo por voz (Alexa) (Joel Chocho)

Líneas de vida: Mecánico, «dispositivo» Amazon Echo + Alexa Cloud, «boundary» InBoundInterpreteVoz, «boundary» OutBoundInterpreteVoz, ControladorLocalizarArticulo, Articulo, Caja, IndicadorLED, «boundary» OutBoundTiraLed, «dispositivo» Raspberry Pi 4 + Tira LED.

1. Mecánico → Echo/Alexa: pide por voz la ubicación del artículo
2. Alexa → InBoundInterpreteVoz: `POST /alexa`: `recibirComandoVoz(comando)`
3. InBoundInterpreteVoz → ControladorLocalizarArticulo: `procesarComandoVoz(termino)`
4. ControladorLocalizarArticulo → Articulo: `consultarCoincidencias(criterio)`
   - **alt [EX 3.1: Artículo no encontrado]**
5. ControladorLocalizarArticulo → OutBoundInterpreteVoz: `enviarConfirmacionVoz(mensaje)`
   - **[Artículo encontrado (el mensaje de voz incluye los avisos de ALT 3.2 y EX 4.1 si ocurren)]**
6. ControladorLocalizarArticulo → Caja: `consultarPorArticulo(codigoArticulo)`
7. ControladorLocalizarArticulo → Articulo: `esStockBajo()`
8. ControladorLocalizarArticulo → IndicadorLED: `consultarPorCaja(codigoCaja)`
9. ControladorLocalizarArticulo → OutBoundTiraLed: `enviarEncendidoLed(indice, color)`
10. OutBoundTiraLed → dispositivo: `POST /led`
11. ControladorLocalizarArticulo → OutBoundInterpreteVoz: `enviarConfirmacionVoz(mensaje)`
12. OutBoundInterpreteVoz → Alexa: respuesta JSON de la skill
13. Alexa → Mecánico: responde por voz estante y caja

Requisito de tiempo: confirmación hablada en ≤ 3 s (RNF-PER-02).

## CU-SER-04 Registrar orden de trabajo (Leonardo Sánchez)

Líneas de vida: Gerente, VistaRegistrarOrdenTrabajo, ControladorRegistrarOrdenTrabajo, Vehiculo, OrdenDeTrabajo, Mecanico.

1. Gerente → Vista: `onBuscarPlacaClick()`
2. Vista → Controlador: `buscarPlaca()`
3. Controlador → Vehiculo: `consultarPorPlaca(placa)`
4. Controlador → OrdenDeTrabajo: `consultarOrdenActiva(placa)`
   - **alt [EX 3.1: Vehículo con orden activa]**
5. Controlador → Vista: `mostrarAlertaOrden()`
   - **[Sin orden activa]**
6. Controlador → Mecanico: `consultarDisponibles()`
7. Controlador → Vista: `mostrarDatosVehiculoYMecanicos()`
8. Gerente → Vista: `onConfirmarOrdenClick()`
9. Vista → Controlador: `confirmarOrden()`
10. Controlador → OrdenDeTrabajo: «create» OrdenDeTrabajo
11. Controlador → Vista: `mostrarFichaOrdenCreada()`

Según la ERS y la GUI, `confirmarOrden()` usa también `validarDatosOrden()` (ALT 7.1, 7.2) y `generarCodigoOrden()` (OT-YYYY-NNN); `buscarPlaca()` cubre ALT 2.1 (placa no registrada, mostrarAlertaOrden) y EX 4.1 (sin mecánicos). La pantalla de datos usa `OrdenDeTrabajo.consultarUltimoKilometraje(placa)`. El mecánico elegido se asigna con el colaborador `asignarMecanico: ControladorAsignarMecanico`.

## CU-ABA-05 Crear pedido de reposición (Josué Ordóñez)

Líneas de vida: Bodeguero, VistaCrearPedidoReposicion, ControladorCrearPedidoReposicion, PedidoReposicion, LineaPedido.

1. Bodeguero → Vista: `onSeleccionarProveedorClick()`
2. Vista → Controlador: `seleccionarProveedor()`
3. Controlador → PedidoReposicion: «create» PedidoReposicion
4. Controlador → Vista: `mostrarCatalogo()`
   - **loop [Por cada artículo]**
5. Bodeguero → Vista: `onAgregarArticuloClick()`
6. Vista → Controlador: `agregarArticulo()`
7. Controlador → LineaPedido: «create» LineaPedido
8. Controlador → PedidoReposicion: `calcularTotal()`
9. Bodeguero → Vista: `onConfirmarEmitirPedidoClick()`
10. Vista → Controlador: `confirmarEmitirPedido()`
11. Controlador → PedidoReposicion: `tieneLineas()`
    - **alt [EX 5.1: Pedido sin artículos]**
12. Controlador → Vista: `mostrarAlertaPedido()`
    - **[Pedido con líneas]**
13. Controlador → PedidoReposicion: `emitir()`
14. Controlador → PedidoReposicion: `guardar()`
15. Controlador → Vista: `mostrarResumenPedido()`

Según la ERS y la GUI: `agregarArticulo()` llama a `validarCantidad(cantidad)` (ALT 3.1) y a `LineaPedido.sumarCantidad(cantidad)` si el artículo ya está (ALT 3.2). El catálogo sale de `consultarCatalogoProveedor: ControladorConsultarCatalogoProveedor.obtenerCatalogo(proveedor)`. Si `guardar()` falla → `mostrarAlertaPedido()` (EX 7.1).

## CU-FIN-01 Emitir factura interna (Diego Añazco)

Líneas de vida: Contador, VistaEmitirFacturaInterna, ControladorEmitirFacturaInterna, ControladorConsultarAvanceServicio (Servicio Técnico), ControladorGenerarCargoServicio, Comprobante.

1. Contador → Vista: `onSolicitarOrdenesPendientesClick()`
2. Vista → Controlador: `solicitarOrdenesPendientes()`
3. Controlador → ControladorConsultarAvanceServicio: `listarOrdenes()`
4. Controlador → Vista: `mostrarOrdenesPendientes()`
5. Contador → Vista: `onSeleccionarOrdenClick()`
6. Vista → Controlador: `seleccionarOrden()`
7. Controlador → ControladorConsultarAvanceServicio: `obtenerAvance(codigoOrden)`
   - **alt [ALT 4.1: Orden no concluida]**
8. Controlador → Vista: `mostrarAlertaFacturacion()`
   - **[Orden «Concluido»]**
9. Contador → Vista: `onEmitirComprobanteClick()`
10. Vista → Controlador: `emitirComprobante()`
11. Controlador → ControladorGenerarCargoServicio: `generarCargoServicio(codigoOrden)`
12. Controlador → Comprobante: «create» Comprobante
13. Controlador → Comprobante: `consolidarCargos(cargos)`
14. Controlador → Comprobante: `guardar()`
15. Controlador → Vista: `mostrarComprobanteEmitido()`

Según la ERS (paso 6 y ALT 6.1): antes de consolidar, si la OT registró repuestos se llama a `generarCargoRepuesto: ControladorGenerarCargoRepuesto.generarCargoRepuesto(codigoOrden)`; si no, se omite. Las órdenes pendientes son las «Concluido» sin comprobante (`Comprobante.obtenerOrdenesFacturadas()` sirve para excluir las ya facturadas). El botón «Descargar PDF» usa `generarPdf(comprobante)` (WeasyPrint). Emisión → `auditoria.registrarAccion(...)`.

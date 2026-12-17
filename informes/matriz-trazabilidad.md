# Matriz de trazabilidad

Generada por `herramientas/matriz_trazabilidad.py` (no editar a mano): las clases salen de `docs/secuencias.md` y las pruebas, de leer `tests/`. `tests/test_trazabilidad.py` falla si un flujo queda sin prueba de API o de GUI.

- Casos de uso: 5 (los 4 del grupo y la variante por voz de CU-INV-07).
- Flujos (básico, ALT y EX de `docs/casos-de-uso.md`): 23; sin prueba: **0**.
- RF por paso: `docs/casos-de-uso.md` da los RF de cada CU y nombra alguno en un paso (ALT 2.1 de SER, paso 9 de FIN). El reparto de los demás RF por flujo es una propuesta a confirmar por el grupo (se cambia en `CASOS`, dentro del generador).

## Joel Chocho

### CU-INV-07 Localizar artículo · RF-INV-07, RF-INV-08, RF-INV-09

| Flujo | RF | Qué verifica | Pruebas de API | Pruebas de GUI |
|---|---|---|---|---|
| Básico | RF-INV-07, RF-INV-08, RF-INV-09 | Ubicación exacta (estante/caja), stock, LED encendido y auditoría | `test_cu_inv_07.py::test_cu_inv_07_basico_ubicacion_exacta_y_led`<br>`test_cu_inv_07.py::test_cu_inv_07_basico_por_nombre_parcial`<br>`test_cu_inv_07_extremo_a_extremo.py::test_localizar_enciende_el_led_y_queda_en_led_local_db`<br>`test_fase_4_api.py::test_localizar_entrega_la_posicion_del_led` | `test_gui_inv_07.py::test_inv_1_inicial`<br>`test_gui_inv_07.py::test_inv_2_ubicacion_mostrada` |
| EX 2.1 | RF-INV-07 | Consulta vacía: pide el nombre o el código | `test_cu_inv_07.py::test_cu_inv_07_ex_2_1_termino_vacio` | `test_gui_inv_07.py::test_inv_6_ex_2_1_consulta_vacia` |
| EX 3.1 | RF-INV-07 | No encontrado: búsqueda fallida en auditoría, sin LED | `test_cu_inv_07.py::test_cu_inv_07_ex_3_1_no_encontrado` | `test_gui_inv_07.py::test_inv_5_ex_3_1_no_encontrado` |
| ALT 3.2 | RF-INV-08 | Stock ≤ mínimo: aviso de inventario crítico | `test_cu_ext_01_alexa.py::test_alexa_stock_bajo_avisa_inventario_critico`<br>`test_cu_inv_07.py::test_cu_inv_07_alt_3_2_stock_bajo` | `test_gui_inv_07.py::test_inv_3_alt_3_2_stock_bajo` |
| EX 4.1 | RF-INV-09 | LED sin respuesta en 2 s: aviso y la búsqueda sigue | `test_cu_inv_07.py::test_cu_inv_07_ex_4_1_led_con_error`<br>`test_cu_inv_07.py::test_cu_inv_07_ex_4_1_led_sin_respuesta_a_tiempo`<br>`test_cu_inv_07.py::test_cu_inv_07_ex_4_1_servicio_led_apagado_rnf_dis_01` | `test_gui_inv_07.py::test_inv_4_ex_4_1_luz_sin_respuesta` |

Otras pruebas del CU (roles, robustez, apagado del LED): `test_cu_inv_07.py::test_cu_inv_07_roles_sin_permiso`, `test_cu_inv_07_apagado.py::test_localizar_marca_el_indicador_encendido`, `test_cu_inv_07_apagado.py::test_led_sin_confirmar_no_marca_encendido`, `test_cu_inv_07_apagado.py::test_confirmar_retiro_apaga`, `test_cu_inv_07_apagado.py::test_confirmar_retiro_solo_gerente_y_bodeguero`, `test_cu_inv_07_apagado.py::test_confirmar_retiro_led_caido_avisa_y_sigue_encendido`, `test_cu_inv_07_apagado.py::test_confirmar_retiro_indice_inexistente`, `test_cu_inv_07_apagado.py::test_confirmar_retiro_requiere_sesion`, `test_cu_inv_07_apagado.py::test_planificador_apaga_al_vencer_tiempo_limite`, `test_cu_inv_07_apagado.py::test_planificador_cuenta_desde_el_encendido_aunque_la_api_se_reinicie`, `test_cu_inv_07_apagado.py::test_planificador_reintenta_si_el_led_no_responde`, `test_cu_inv_07_apagado.py::test_planificador_sin_fecha_cuenta_desde_que_lo_ve`, `test_cu_inv_07_apagado.py::test_planificador_olvida_el_led_apagado_por_el_usuario`, `test_cu_inv_07_apagado.py::test_lifespan_arranca_y_detiene_el_planificador`, `test_cu_inv_07_extremo_a_extremo.py::test_rnf_per_01_50_busquedas_percentil_95`, `test_robustez_cu.py::test_cu_inv_07_articulo_sin_caja_avisa_sin_led`, `test_robustez_cu.py::test_cu_inv_07_caja_sin_indicador_avisa_sin_led`

| Clase del diagrama | Subpaquete | Archivo |
|---|---|---|
| `VistaLocalizarArticulo` | Vista | `geartrace_web/inv/Vista/VistaLocalizarArticulo.py` |
| `InBoundTemporizadorLed` | Vista | `geartrace_api/geartrace/inv/Vista/InBoundTemporizadorLed.py` |
| `OutBoundTiraLed` | Vista | `geartrace_api/geartrace/inv/Vista/OutBoundTiraLed.py` |
| `ControladorActivarIndicadorLed` | Controlador | `geartrace_api/geartrace/inv/Controlador/ControladorActivarIndicadorLed.py` |
| `ControladorApagarIndicadorLed` | Controlador | `geartrace_api/geartrace/inv/Controlador/ControladorApagarIndicadorLed.py` |
| `ControladorAuditoria` | Controlador | `geartrace_api/geartrace/seg/Controlador/ControladorAuditoria.py` |
| `ControladorLocalizarArticulo` | Controlador | `geartrace_api/geartrace/inv/Controlador/ControladorLocalizarArticulo.py` |
| `ControladorValidarRol` | Controlador | `geartrace_api/geartrace/seg/Controlador/ControladorValidarRol.py` |
| `Articulo` | Modelo | `geartrace_api/geartrace/inv/Modelo/Articulo.py` |
| `Caja` | Modelo | `geartrace_api/geartrace/inv/Modelo/Caja.py` |
| `IndicadorLED` | Modelo | `geartrace_api/geartrace/inv/Modelo/IndicadorLED.py` |

| RNF | Resultado medido | Estado |
|---|---|---|
| RNF-PER-01 | p95 21 ms (mediana 14 ms, máximo 42 ms); 50 de 50 en ≤ 2 s; 50 encendidos confirmados en led_local.db | ✅ |
| RNF-DIS-01 | 60 de 60 completas (100%), 60 con aviso, 60 de 60 en ≤ 2 s | ✅ |
| RNF-USA-01 | 6 de 6 pantallas sin scroll horizontal a 320 px | ✅ |

### CU-EXT-01 Interacción por comandos de voz (invoca CU-INV-07) · RF-INV-07, RF-INV-08, RF-INV-09

| Flujo | RF | Qué verifica | Pruebas de API | Pruebas de GUI |
|---|---|---|---|---|
| Básico | RF-INV-07 | La skill entrega la pieza y GearTrace responde la ubicación por voz | `test_cu_ext_01_alexa.py::test_alexa_encontrado_con_ubicacion_y_led`<br>`test_cu_inv_07.py::test_cu_ext_01_basico_confirma_por_voz` | — (sin pantalla: voz) |
| EX 2.1 | RF-INV-07 | Comando no reconocido: pide repetir | `test_cu_ext_01_alexa.py::test_alexa_slot_vacio_pide_repetir`<br>`test_cu_ext_01_alexa.py::test_alexa_intent_no_reconocido_pide_repetir`<br>`test_cu_inv_07.py::test_cu_ext_01_ex_2_1_comando_no_reconocido` | — (sin pantalla: voz) |
| EX 5.1 | RF-INV-07 | Repuesto inexistente: «no encontrado», sin LED | `test_cu_ext_01_alexa.py::test_alexa_no_encontrado_sin_led`<br>`test_cu_inv_07.py::test_cu_ext_01_ex_5_1_repuesto_inexistente` | — (sin pantalla: voz) |
| EX 5.2 | RF-INV-09 | Controlador LED no disponible: ubicación sin luz y advertencia | `test_cu_ext_01_alexa.py::test_alexa_led_caido_avisa_y_da_la_ubicacion`<br>`test_cu_inv_07.py::test_cu_ext_01_ex_5_2_led_no_disponible_y_stock_bajo` | — (sin pantalla: voz) |

Otras pruebas del CU (roles, robustez, apagado del LED): `test_cu_ext_01_alexa.py::test_alexa_bienvenida_pregunta_la_pieza`, `test_cu_ext_01_alexa.py::test_alexa_ayuda_y_salir`, `test_cu_ext_01_alexa.py::test_alexa_queda_en_auditoria`, `test_cu_ext_01_alexa.py::test_alexa_otra_skill_rechazada`, `test_cu_ext_01_alexa.py::test_alexa_sin_firma_rechazada`, `test_cu_ext_01_alexa.py::test_alexa_firma_con_certificado_falso_rechazada`

| Clase del diagrama | Subpaquete | Archivo |
|---|---|---|
| `InBoundInterpreteVoz` | Vista | `geartrace_api/geartrace/inv/Vista/InBoundInterpreteVoz.py` |
| `OutBoundInterpreteVoz` | Vista | `geartrace_api/geartrace/inv/Vista/OutBoundInterpreteVoz.py` |
| `OutBoundTiraLed` | Vista | `geartrace_api/geartrace/inv/Vista/OutBoundTiraLed.py` |
| `ControladorLocalizarArticulo` | Controlador | `geartrace_api/geartrace/inv/Controlador/ControladorLocalizarArticulo.py` |
| `Articulo` | Modelo | `geartrace_api/geartrace/inv/Modelo/Articulo.py` |
| `Caja` | Modelo | `geartrace_api/geartrace/inv/Modelo/Caja.py` |
| `IndicadorLED` | Modelo | `geartrace_api/geartrace/inv/Modelo/IndicadorLED.py` |

| RNF | Resultado medido | Estado |
|---|---|---|
| RNF-PER-02 | se mide con el Echo real (PRUEBA-LOCAL.md) | ↗ |

## Leonardo Sánchez

### CU-SER-04 Registrar orden de trabajo · RF-SER-03, RF-SER-04, RF-SER-05

| Flujo | RF | Qué verifica | Pruebas de API | Pruebas de GUI |
|---|---|---|---|---|
| Básico | RF-SER-04, RF-SER-05 | Placa → vehículo y mecánicos → OT OT-YYYY-NNN «En Diagnóstico» | `test_cu_ser_04.py::test_cu_ser_04_basico_buscar_placa_muestra_vehiculo_y_mecanicos`<br>`test_cu_ser_04.py::test_cu_ser_04_basico_confirmar_crea_ot_en_diagnostico` | `test_gui_ser_04.py::test_ser_1_estado_inicial`<br>`test_gui_ser_04.py::test_ser_2_vehiculo_y_mecanicos`<br>`test_gui_ser_04.py::test_ser_3_orden_creada` |
| ALT 2.1 | RF-SER-03 | Vehículo no registrado: aviso para registrarlo (la pantalla de registro no se implementa) | `test_cu_ser_04.py::test_cu_ser_04_alt_2_1_vehiculo_no_registrado` | `test_gui_ser_04.py::test_ser_4_alt_2_1_vehiculo_no_registrado` |
| EX 3.1 | RF-SER-04 | Orden activa: «El vehículo ya tiene la orden … activa» | `test_cu_ser_04.py::test_cu_ser_04_ex_3_1_orden_activa` | `test_gui_ser_04.py::test_ser_5_ex_3_1_orden_activa` |
| EX 4.1 | RF-SER-05 | Sin mecánicos disponibles | `test_cu_ser_04.py::test_cu_ser_04_ex_4_1_sin_mecanicos` | `test_gui_ser_04.py::test_ser_6_ex_4_1_sin_mecanicos` |
| ALT 7.1 | RF-SER-04 | Datos incompletos: pide completarlos | `test_cu_ser_04.py::test_cu_ser_04_alt_7_1_datos_incompletos`<br>`test_cu_ser_04.py::test_cu_ser_04_alt_7_1_mecanico_no_disponible` | `test_gui_ser_04.py::test_ser_7_alt_7_1_datos_incompletos` |
| ALT 7.2 | RF-SER-04 | Kilometraje menor al último: pide confirmar | `test_cu_ser_04.py::test_cu_ser_04_alt_7_2_kilometraje_menor_pide_confirmar_y_luego_continua` | `test_gui_ser_04.py::test_ser_8_alt_7_2_kilometraje_menor_y_segunda_pulsacion` |

Otras pruebas del CU (roles, robustez, apagado del LED): `test_cu_ser_04.py::test_cu_ser_04_solo_gerente`, `test_robustez_cu.py::test_cu_ser_04_error_de_bd_no_deja_la_orden`

| Clase del diagrama | Subpaquete | Archivo |
|---|---|---|
| `VistaRegistrarOrdenTrabajo` | Vista | `geartrace_web/ser/Vista/VistaRegistrarOrdenTrabajo.py` |
| `ControladorAsignarMecanico` | Controlador | `geartrace_api/geartrace/ser/Controlador/ControladorAsignarMecanico.py` |
| `ControladorRegistrarOrdenTrabajo` | Controlador | `geartrace_api/geartrace/ser/Controlador/ControladorRegistrarOrdenTrabajo.py` |
| `ControladorValidarRol` | Controlador | `geartrace_api/geartrace/seg/Controlador/ControladorValidarRol.py` |
| `Gerente` | Modelo | `geartrace_api/geartrace/seg/Modelo/Gerente.py` |
| `Mecanico` | Modelo | `geartrace_api/geartrace/ser/Modelo/Mecanico.py` |
| `OrdenDeTrabajo` | Modelo | `geartrace_api/geartrace/ser/Modelo/OrdenDeTrabajo.py` |
| `Vehiculo` | Modelo | `geartrace_api/geartrace/ser/Modelo/Vehiculo.py` |

| RNF | Resultado medido | Estado |
|---|---|---|
| RNF-USA-01 | 6 de 6 pantallas sin scroll horizontal a 320 px | ✅ |

## Josué Ordóñez

### CU-ABA-05 Crear pedido de reposición · RF-ABA-02, RF-ABA-05

| Flujo | RF | Qué verifica | Pruebas de API | Pruebas de GUI |
|---|---|---|---|---|
| Básico | RF-ABA-02, RF-ABA-05 | Proveedor → catálogo → líneas → pedido «Generado» y PDF | `test_cu_aba_05.py::test_cu_aba_05_basico_seleccionar_agregar_y_emitir`<br>`test_cu_aba_05.py::test_cu_aba_05_basico_pdf_en_menos_de_3_s`<br>`test_fase_4_api.py::test_seleccionar_proveedor_lista_proveedores_activos`<br>`test_fase_4_api.py::test_seleccionar_proveedor_con_ruc_trae_su_catalogo` | `test_gui_aba_05.py::test_aba_1_catalogo_del_proveedor`<br>`test_gui_aba_05.py::test_aba_2_articulos_agregados`<br>`test_gui_aba_05.py::test_aba_3_pedido_emitido`<br>`test_gui_aba_05.py::test_aba_clics_rapidos_no_cambian_el_articulo` |
| ALT 3.1 | RF-ABA-05 | Cantidad no válida: debe ser entero positivo | `test_cu_aba_05.py::test_cu_aba_05_alt_3_1_cantidad_no_valida` | `test_gui_aba_05.py::test_aba_4_alt_3_1_cantidad_no_valida` |
| ALT 3.2 | RF-ABA-05 | Artículo duplicado: suma la cantidad | `test_cu_aba_05.py::test_cu_aba_05_alt_3_2_articulo_duplicado_suma_cantidad` | `test_gui_aba_05.py::test_aba_5_alt_3_2_articulo_duplicado` |
| EX 5.1 | RF-ABA-05 | Sin artículos: no se emite | `test_cu_aba_05.py::test_cu_aba_05_ex_5_1_pedido_sin_articulos` | `test_gui_aba_05.py::test_aba_6_ex_5_1_pedido_sin_articulos` |
| EX 7.1 | RF-ABA-05 | Error de BD: aviso sin perder datos en pantalla | `test_cu_aba_05.py::test_cu_aba_05_ex_7_1_error_de_bd_conserva_los_datos` | `test_gui_aba_05.py::test_aba_7_ex_7_1_error_al_guardar` |

Otras pruebas del CU (roles, robustez, apagado del LED): `test_cu_aba_05.py::test_cu_aba_05_pdf_de_borrador_no_existe`, `test_cu_aba_05.py::test_cu_aba_05_articulo_fuera_del_catalogo`, `test_cu_aba_05.py::test_cu_aba_05_pedido_emitido_ya_no_se_edita`, `test_cu_aba_05.py::test_cu_aba_05_roles`

| Clase del diagrama | Subpaquete | Archivo |
|---|---|---|
| `VistaCrearPedidoReposicion` | Vista | `geartrace_web/aba/Vista/VistaCrearPedidoReposicion.py` |
| `ControladorConsultarCatalogoProveedor` | Controlador | `geartrace_api/geartrace/aba/Controlador/ControladorConsultarCatalogoProveedor.py` |
| `ControladorCrearPedidoReposicion` | Controlador | `geartrace_api/geartrace/aba/Controlador/ControladorCrearPedidoReposicion.py` |
| `ControladorValidarRol` | Controlador | `geartrace_api/geartrace/seg/Controlador/ControladorValidarRol.py` |
| `LineaPedido` | Modelo | `geartrace_api/geartrace/aba/Modelo/LineaPedido.py` |
| `PedidoReposicion` | Modelo | `geartrace_api/geartrace/aba/Modelo/PedidoReposicion.py` |
| `Proveedor` | Modelo | `geartrace_api/geartrace/aba/Modelo/Proveedor.py` |

| RNF | Resultado medido | Estado |
|---|---|---|
| RNF-COM-01 | máximo 69 ms (mediana 58 ms) | ✅ |
| RNF-PER-04 | consulta catalogo p95 229 ms; localizar articulo p95 321 ms; emitir pedido p95 319 ms | ✅ |
| RNF-USA-01 | 6 de 6 pantallas sin scroll horizontal a 320 px | ✅ |

## Diego Añazco

### CU-FIN-01 Emitir factura interna · RF-FIN-01, RF-FIN-02, RF-FIN-03

| Flujo | RF | Qué verifica | Pruebas de API | Pruebas de GUI |
|---|---|---|---|---|
| Básico | RF-FIN-01, RF-FIN-02, RF-FIN-03 | OT concluida → cargos de servicio y repuestos → comprobante «Pendiente de Cobro» y PDF | `test_cu_fin_01.py::test_cu_fin_01_basico_lista_ordenes_pendientes`<br>`test_cu_fin_01.py::test_cu_fin_01_basico_seleccionar_orden_concluida`<br>`test_cu_fin_01.py::test_cu_fin_01_basico_emite_con_cargo_de_servicio_y_de_repuestos`<br>`test_cu_fin_01.py::test_cu_fin_01_basico_pdf_del_comprobante` | `test_gui_fin_01.py::test_fin_1_ordenes_pendientes`<br>`test_gui_fin_01.py::test_fin_2_orden_seleccionada`<br>`test_gui_fin_01.py::test_fin_3_factura_emitida` |
| ALT 4.1 | RF-FIN-01 | OT no concluida: «La OT debe estar en estado Concluido» | `test_cu_fin_01.py::test_cu_fin_01_alt_4_1_orden_no_concluida` | `test_gui_fin_01.py::test_fin_4_alt_4_1_orden_no_concluida` |
| ALT 6.1 | RF-FIN-02 | Sin repuestos: se omite ese cargo | `test_cu_fin_01.py::test_cu_fin_01_alt_6_1_sin_repuestos_omite_ese_cargo` | `test_gui_fin_01.py::test_fin_5_alt_6_1_orden_sin_repuestos` |

Otras pruebas del CU (roles, robustez, apagado del LED): `test_cu_fin_01.py::test_cu_fin_01_orden_inexistente`, `test_cu_fin_01.py::test_rnf_sec_02_solo_contador_y_gerente_emiten_factura`, `test_robustez_cu.py::test_cu_fin_01_error_de_bd_no_emite`, `test_robustez_cu.py::test_cu_fin_01_orden_ya_facturada`

| Clase del diagrama | Subpaquete | Archivo |
|---|---|---|
| `VistaEmitirFacturaInterna` | Vista | `geartrace_web/fin/Vista/VistaEmitirFacturaInterna.py` |
| `ControladorAuditoria` | Controlador | `geartrace_api/geartrace/seg/Controlador/ControladorAuditoria.py` |
| `ControladorConsultarAvanceServicio` | Controlador | `geartrace_api/geartrace/ser/Controlador/ControladorConsultarAvanceServicio.py` |
| `ControladorEmitirFacturaInterna` | Controlador | `geartrace_api/geartrace/fin/Controlador/ControladorEmitirFacturaInterna.py` |
| `ControladorGenerarCargoRepuesto` | Controlador | `geartrace_api/geartrace/fin/Controlador/ControladorGenerarCargoRepuesto.py` |
| `ControladorGenerarCargoServicio` | Controlador | `geartrace_api/geartrace/fin/Controlador/ControladorGenerarCargoServicio.py` |
| `ControladorValidarRol` | Controlador | `geartrace_api/geartrace/seg/Controlador/ControladorValidarRol.py` |
| `Cargo` | Modelo | `geartrace_api/geartrace/fin/Modelo/Cargo.py` |
| `Comprobante` | Modelo | `geartrace_api/geartrace/fin/Modelo/Comprobante.py` |

| RNF | Resultado medido | Estado |
|---|---|---|
| RNF-SEC-02 | 24 de 48 verificadas, 24 pendientes (5 operaciones sin implementar), 0 fallas | 🟡 |
| RNF-SEC-03 | 20 de 20 emisiones en auditoría (20 con usuario); UPDATE rechazado, DELETE rechazado en PostgreSQL | 🟡 |
| RNF-COM-01 | máximo 69 ms (mediana 58 ms) | ✅ |
| RNF-USA-01 | 6 de 6 pantallas sin scroll horizontal a 320 px | ✅ |

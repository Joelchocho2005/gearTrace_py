# Requisitos no funcionales medidos en local

Generado por `herramientas/informe_rnf.py` el 10/12/2026 22:51 a partir de `informes/datos/*.json` (no editar a mano).
Equipo: Linux 7.3.8-1-cachyos, Python 3.13.17. API y servicio LED simulado en el mismo PC; con la Raspberry real se suma la latencia de la red local (PC → Raspberry), que no se incluye aquí.

## Resumen

| RNF | Criterio | Resultado medido | Estado |
|---|---|---|---|
| RNF-PER-01 | Luz encendida en ≤ 2 s en 95 de cada 100 solicitudes | p95 27 ms (mediana 19 ms, máximo 27 ms); 50 de 50 en ≤ 2 s; 50 encendidos confirmados en led_local.db | ✅ cumple |
| RNF-DIS-01 | 100 % de búsquedas completadas aunque las luces fallen, con aviso en ≤ 2 s | 60 de 60 completas (100%), 60 con aviso, 60 de 60 en ≤ 2 s | ✅ cumple |
| RNF-PER-04 | 20 usuarios: catálogo < 0,5 s, emisiones < 1 s (1 min) | consulta catalogo p95 229 ms; localizar articulo p95 321 ms; emitir pedido p95 319 ms | ✅ cumple |
| RNF-PER-04 (humo en pytest) | 20 usuarios sin errores (15 s, carga y API en el mismo proceso: los tiempos no valen como medición) | consulta catalogo p95 648 ms; localizar articulo p95 790 ms; emitir pedido p95 772 ms | ℹ️ 0 errores |
| RNF-COM-01 | PDF del pedido en ≤ 3 s, legible sin instalar nada | máximo 79 ms (mediana 71 ms) | ✅ cumple |
| RNF-SEC-02 | Facturación: solo Contador y Gerente; el Cliente solo ve lo suyo; demás roles rechazados | 18 de 48 verificadas, 30 pendientes (5 operaciones sin implementar), 0 fallas | 🟡 cumple en lo implementado |
| RNF-SEC-03 | 100 % de emisiones, pagos y anulaciones en auditoría inalterable | 20 de 20 emisiones en auditoría (20 con usuario); UPDATE rechazado, DELETE rechazado en PostgreSQL | 🟡 cumple en lo implementado |
| RNF-USA-01 | Uso desde celular sin scroll lateral (mecánico) | 7 de 7 pantallas sin scroll horizontal a 320 px | ✅ cumple |
| RNF-PER-02 | Respuesta de voz en ≤ 3 s | no medible con las pruebas | ↗ ver abajo |
| RNF-PER-03 | Cambio de estado de OT visible en < 1,5 s (SSE) | no medible con las pruebas | ↗ ver abajo |
| RNF-DIS-02 | Registrar/consultar OT disponible 99,5 % del horario laboral | no medible con las pruebas | ↗ ver abajo |
| RNF-STO-01 | Copia diaria guardada 7 días; recuperación ≤ 1 h | no medible con las pruebas | ↗ ver abajo |
| RNF-SEC-01 | Datos financieros cifrados en tránsito (HTTPS) | no medible con las pruebas | ↗ ver abajo |

## Detalle

### RNF-PER-01 · Luz encendida en ≤ 2 s

- **Criterio:** Luz encendida en ≤ 2 s en 95 de cada 100 solicitudes
- **Cómo se midió:** 50 localizaciones seguidas como Mecánico (5 términos distintos) contra la API con el servicio LED simulado por HTTP; se cuenta desde que se envía la búsqueda hasta que llega la respuesta con el LED confirmado, y se revisa la bitácora `comando_led` de `led_local.db`.
- **Resultado:** p95 27 ms (mediana 19 ms, máximo 27 ms); 50 de 50 en ≤ 2 s; 50 encendidos confirmados en led_local.db → ✅ cumple
- **Prueba:** `tests/rnf/test_rnf_rendimiento.py::test_rnf_per_01_50_localizaciones`

### RNF-DIS-01 · Búsquedas completas aunque las luces fallen

- **Criterio:** 100 % de búsquedas completadas aunque las luces fallen, con aviso en ≤ 2 s
- **Cómo se midió:** 30 localizaciones con el servicio LED apagado y 30 con un servicio que acepta la conexión y nunca responde, usando la OutBoundTiraLed real (tope `LED_TIEMPO_ESPERA_SEG` = 2 s).
- **Resultado:** 60 de 60 completas (100%), 60 con aviso, 60 de 60 en ≤ 2 s → ✅ cumple
- **Prueba:** `tests/rnf/test_rnf_rendimiento.py::test_rnf_dis_01_60_busquedas_con_el_led_fallando`

| Escenario | Búsquedas | Completas con ubicación | Con aviso EX 4.1 | Mediana | Máximo | ≤ 2 s |
|---|---|---|---|---|---|---|
| Servicio LED apagado (conexión rechazada) | 30 | 30 | 30 | 17 ms | 22 ms | 30 |
| Servicio LED colgado (sin respuesta) | 30 | 30 | 30 | 1810 ms | 1813 ms | 30 |

### RNF-PER-04 · carga con 20 usuarios (herramientas/carga_rnf_per_04.py)

20 usuarios simultáneos durante 1 min (2026-12-10T20:13:47). Criterio: percentil 95 por debajo del umbral y sin errores.

| Operación | Peticiones | Errores | Mediana | p95 | Máximo | Umbral | Resultado |
|---|---|---|---|---|---|---|---|
| Consulta de catálogo de proveedor | 2213 | 0 | 154 ms | 229 ms | 386 ms | < 500 ms | ✅ cumple |
| Localizar artículo | 2213 | 0 | 237 ms | 321 ms | 520 ms | < 500 ms | ✅ cumple |
| Emitir pedido de reposición | 453 | 0 | 234 ms | 319 ms | 506 ms | < 1,00 s | ✅ cumple |

### RNF-PER-04 · prueba de humo dentro de pytest (SQLite)

20 usuarios simultáneos durante 0.25 min (2026-12-10T22:51:22). Criterio: percentil 95 por debajo del umbral y sin errores.

| Operación | Peticiones | Errores | Mediana | p95 | Máximo | Umbral | Resultado |
|---|---|---|---|---|---|---|---|
| Consulta de catálogo de proveedor | 450 | 0 | 125 ms | 648 ms | 1,73 s | < 500 ms | ❌ no cumple |
| Localizar artículo | 450 | 0 | 181 ms | 790 ms | 2,02 s | < 500 ms | ❌ no cumple |
| Emitir pedido de reposición | 98 | 0 | 133 ms | 772 ms | 1,33 s | < 1,00 s | ✅ cumple |
> Solo comprueba que 20 usuarios simultáneos no producen errores. El generador de carga y la API comparten el proceso (y el GIL de Python) y la base es SQLite, así que sus tiempos no cuentan para el criterio; el valor válido es el de la tabla anterior (procesos aparte y PostgreSQL).


### RNF-COM-01 · PDF en ≤ 3 s, legible sin instalar nada

- **Criterio:** PDF del pedido en ≤ 3 s, legible sin instalar nada
- **Cómo se midió:** 5 descargas del PDF de un pedido emitido con 3 líneas y 5 del PDF de una factura interna, generados con WeasyPrint dentro de la API; se verifica la cabecera `application/pdf` y la firma `%PDF`.
- **Resultado:** máximo 79 ms (mediana 71 ms) → ✅ cumple
- **Prueba:** `tests/rnf/test_rnf_rendimiento.py::test_rnf_com_01_pdf_en_3_s`

| Documento | Descargas | Mediana | Máximo | Tamaño |
|---|---|---|---|---|
| Pedido de reposición (CU-ABA-05) | 5 | 73 ms | 79 ms | 10 KB |
| Factura interna (CU-FIN-01) | 5 | 68 ms | 70 ms | 10 KB |

### RNF-SEC-02 · Facturación solo para Contador y Gerente

- **Criterio:** Facturación: solo Contador y Gerente; el Cliente solo ve lo suyo; demás roles rechazados
- **Cómo se midió:** 48 pruebas: las 8 operaciones de FIN × los 6 roles de demostración. En las implementadas se comprueba que Contador y Gerente pueden y los demás reciben 403 sin que se cree nada (en los cargos se cuenta lo que quedó en la base). Las no implementadas cuentan como pendientes; «el Cliente solo ve lo suyo» depende de Consultar comprobantes (pendiente).
- **Resultado:** 18 de 48 verificadas, 30 pendientes (5 operaciones sin implementar), 0 fallas → 🟡 cumple en lo implementado
- **Prueba:** `tests/rnf/test_rnf_seguridad.py::test_rnf_sec_02_operacion_por_rol`

| Operación | Gerente | Mecánico | Bodeguero | Contador | Cliente | Proveedor |
|---|---|---|---|---|---|---|
| Emitir factura interna | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Generar cargo por servicio | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Generar cargo por repuesto | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Consultar cargos | ⏳ | ⏳ | ⏳ | ⏳ | ⏳ | ⏳ |
| Registrar pago | ⏳ | ⏳ | ⏳ | ⏳ | ⏳ | ⏳ |
| Consultar transacciones | ⏳ | ⏳ | ⏳ | ⏳ | ⏳ | ⏳ |
| Anular comprobante | ⏳ | ⏳ | ⏳ | ⏳ | ⏳ | ⏳ |
| Consultar comprobantes | ⏳ | ⏳ | ⏳ | ⏳ | ⏳ | ⏳ |

### RNF-SEC-03 · Auditoría inalterable

- **Criterio:** 100 % de emisiones, pagos y anulaciones en auditoría inalterable
- **Cómo se midió:** 20 facturas internas emitidas (Contador y Gerente alternados), más 2 intentos rechazados; se busca en `seg.registro_auditoria` una entrada con el número de cada comprobante y su usuario. Luego se intenta UPDATE y DELETE sobre la tabla en PostgreSQL (trigger PL/pgSQL). Pagos y anulaciones están pendientes (sus controladores no están implementados).
- **Resultado:** 20 de 20 emisiones en auditoría (20 con usuario); UPDATE rechazado, DELETE rechazado en PostgreSQL → 🟡 cumple en lo implementado
- **Prueba:** `tests/rnf/test_rnf_seguridad.py::test_rnf_sec_03_*`

### RNF-USA-01 · Uso desde el celular sin scroll lateral

- **Criterio:** Uso desde celular sin scroll lateral (mecánico)
- **Cómo se midió:** Playwright con Chromium a 320 × 700 px: se compara el ancho del documento con el de la ventana en cada pantalla de los 4 CU, la PWA y el inicio de sesión, con el menú cerrado y abierto, y en ABA con una tabla con datos.
- **Resultado:** 7 de 7 pantallas sin scroll horizontal a 320 px → ✅ cumple
- **Prueba:** `tests/gui/test_gui_general.py::test_320_px_*`

| App | Pantalla | Sin scroll a 320 px |
|---|---|---|
| web | /inv/localizar-articulo | ✅ |
| web | /ser/registrar-orden-trabajo | ✅ |
| web | /aba/crear-pedido-reposicion | ✅ |
| escritorio | /fin/emitir-factura-interna | ✅ |
| movil | / | ✅ |
| web | /seg/iniciar-sesion | ✅ |
| web | /aba/crear-pedido-reposicion con líneas | ✅ |

## RNF que no se miden con las pruebas

| RNF | Criterio | Por qué / cómo se verifica |
|---|---|---|
| RNF-PER-02 | Respuesta de voz en ≤ 3 s | Necesita el Echo real y la skill en Alexa Cloud (llega por ngrok al PC). En local se prueba la lógica de `/alexa` con JSON de ejemplo (`tests/api/test_cu_ext_01_alexa.py`); el tiempo hablado se mide con el Echo. |
| RNF-PER-03 | Cambio de estado de OT visible en < 1,5 s (SSE) | Las pantallas de avance de OT (CU-SER y CU-CLI de seguimiento) no están entre los 4 CU implementados. |
| RNF-DIS-02 | Registrar/consultar OT disponible 99,5 % del horario laboral | Montaje sin nube (PRUEBA-LOCAL.md): depende de que el PC del taller esté encendido; no se mide. |
| RNF-STO-01 | Copia diaria guardada 7 días; recuperación ≤ 1 h | El respaldo diseñado era de Supabase con GitHub Actions; en el montaje local queda pendiente (`pg_dump` programado en el PC). |
| RNF-SEC-01 | Datos financieros cifrados en tránsito (HTTPS) | En el montaje local los datos financieros no salen del PC (app del contador → API en 127.0.0.1); por la red solo viajan órdenes del LED (con clave) y la voz de Alexa, que va por HTTPS (ngrok). |

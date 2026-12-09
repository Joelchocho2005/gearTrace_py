# Casos de uso que se implementan completos (texto de la ERS vigente)

Fuente: ERS IEEE 830 del grupo (PDF vigente en Drive/Entregable). Aquí está solo lo necesario para programar. Los demás CU de los seis módulos están en la ERS; su estructura de clases está en `clases-por-modulo.md`.

## CU-INV-07 Localizar artículo (Joel Chocho) · RF-INV-07, RF-INV-08, RF-INV-09
Actores: Mecánico, Bodeguero, Intérprete de voz. Incluye Buscar artículo y Activar indicador LED.

Flujo básico
1. GearTrace muestra el mensaje de bienvenida y las instrucciones de consulta.
2. El mecánico ingresa el término de búsqueda (nombre o código).
3. GearTrace consulta el inventario, valida coincidencias y encuentra la ubicación física.
4. Activa el LED de la caja y registra el evento en la auditoría de búsqueda.
5. Responde con la ubicación exacta (estante/caja) y el stock disponible.

- EX 2.1 Consulta vacía o no reconocida: pide reintentar o especificar nombre/código; vuelve al paso 2.
- EX 3.1 Artículo no encontrado: registra el intento como búsqueda fallida; notifica que el artículo no existe o no está registrado; termina.
- ALT 3.2 Stock bajo: si disponible ≤ stock mínimo, adjunta advertencia de inventario crítico y sigue en el paso 4.
- EX 4.1 Controlador LED no disponible: si la Raspberry Pi no responde en 2 s, muestra advertencia, omite la luz y sigue en el paso 5.

## CU-EXT-01 Interacción por comandos de voz (invoca CU-INV-07)
1. El mecánico invoca la skill de GearTrace. 2. Alexa captura el nombre o código de la pieza. 3. Alexa identifica la intención. 4. Alexa envía una petición HTTPS al backend. 5. GearTrace valida el repuesto e instruye a la Raspberry Pi. 6. Alexa confirma verbalmente.
- EX 2.1 Comando no reconocido: Alexa pide repetir.
- EX 5.1 Repuesto inexistente: responde «no encontrado», sin LED.
- EX 5.2 Controlador no disponible: confirma la ubicación sin luz y advierte el fallo.
Interfaces: Alexa Skills Kit, HTTPS (TLS 1.2+), JSON.

## CU-SER-04 Registrar orden de trabajo (Leonardo Sánchez) · RF-SER-03, RF-SER-04, RF-SER-05
Actor: Gerente.
1. El gerente pide crear una OT e ingresa la placa. 2. Valida que el vehículo exista. 3. Verifica que no tenga OT activa. 4. Verifica mecánicos disponibles. 5. Muestra datos del vehículo y mecánicos disponibles. 6. El gerente registra kilometraje, motivo de ingreso y elige mecánico. 7. Valida consistencia. 8. Genera código OT-YYYY-NNN. 9. Registra la OT en «En Diagnóstico». 10. Muestra confirmación y ficha.
- ALT 2.1 Vehículo no registrado: notifica y permite ir al registro de vehículo (RF-SER-03) sin perder la sesión; luego vuelve al paso 2.
- EX 3.1 Orden activa: si hay OT en «En Diagnóstico», «En Proceso» o «En Espera de Repuestos», rechaza con «El vehículo ya tiene la orden OT-YYYY-NNN activa».
- EX 4.1 Sin mecánicos: rechaza con «No existen mecánicos disponibles por el momento».
- ALT 7.1 Datos incompletos (kilometraje, motivo o mecánico): alerta para completar.
- ALT 7.2 Kilometraje menor al último servicio: alerta que pide confirmar el valor antes del paso 8.

## CU-ABA-05 Crear pedido de reposición (Josué Ordóñez) · RF-ABA-02, RF-ABA-05
Actor: Bodeguero (la tabla de CU de la ERS también nombra al Gerente).
1. Selecciona el proveedor de la lista. 2. Se despliega el catálogo de ese proveedor y se habilitan artículo y cantidad. 3. Elige artículo, cantidad y pulsa «Agregar al pedido». 4. Valida entero positivo, agrega la línea, calcula subtotal y total. 5. Revisa y pulsa «Confirmar y emitir pedido». 6. Verifica que haya al menos una línea. 7. Genera el código único del pedido, asigna fecha/hora, estado «Generado», guarda y muestra el resumen.
- ALT 3.1 Cantidad no válida (≤ 0, decimal o vacía): aviso «la cantidad debe ser un entero positivo», no agrega.
- ALT 3.2 Artículo duplicado: suma la cantidad a la línea existente y actualiza subtotal.
- EX 5.1 Sin artículos: bloquea con «Debe ingresar al menos un artículo para poder generar el pedido».
- EX 7.1 Fallo de BD: «Error al guardar el pedido. Intente nuevamente», conservando los datos en pantalla.

## CU-FIN-01 Emitir factura interna (Diego Añazco) · RF-FIN-01, RF-FIN-02, RF-FIN-03
Actor: Contador.
1. Pide ver las OT pendientes de facturar. 2. Se listan las OT sin comprobante. 3. Elige una OT. 4. Valida el estado. 5. Genera cargo por servicio. 6. Genera cargo por repuesto. 7. Consolida y calcula el total. 8. Registra el comprobante en «Pendiente de Cobro». 9. Muestra el comprobante (PDF interno según RF-FIN-01).
- ALT 4.1 OT no concluida: rechaza con «La OT debe estar en estado Concluido».
- ALT 6.1 Sin repuestos: omite el cargo por repuesto y sigue en el paso 7.

## Requisitos no funcionales que afectan a estos CU
| Código | Qué exige |
|---|---|
| RNF-PER-01 | Luz encendida en ≤ 2 s en 95 de 100 solicitudes (CU-INV-07/08) |
| RNF-DIS-01 | 100 % de búsquedas completadas aunque las luces fallen, con aviso en ≤ 2 s |
| RNF-PER-02 | Respuesta de voz en ≤ 3 s |
| RNF-PER-03 | Cambio de estado de OT visible en < 1,5 s en pantallas de gerente y cliente (SSE) |
| RNF-USA-01 | Uso desde celular sin scroll lateral (mecánico) |
| RNF-DIS-02 | Registrar/consultar OT disponible 99,5 % del horario laboral (vigía cada minuto) |
| RNF-PER-04 | 20 usuarios: consultas de catálogo < 0,5 s y emisiones < 1 s |
| RNF-COM-01 | PDF del pedido en ≤ 3 s, legible sin instalar nada |
| RNF-STO-01 | Copia diaria guardada 7 días; recuperación ≤ 1 h |
| RNF-SEC-01 | Datos financieros siempre cifrados en tránsito (HTTPS) |
| RNF-SEC-02 | Facturación: solo Contador y Gerente; el Cliente solo ve lo suyo; demás roles rechazados |
| RNF-SEC-03 | 100 % de emisiones, pagos y anulaciones en auditoría inalterable |
| REQ-IU-03 | Autenticación obligatoria; el menú oculta lo que el rol no puede usar |

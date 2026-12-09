# Estándar de diseño visual de la interfaz gráfica

**GearTrace: sistema de gestión logística para talleres mecánicos**

- **Proyecto:** GearTrace, Ingeniería de Software, Universidad de Cuenca
- **Documento:** Anexo del Documento de Diseño de Software (DDS), sección de diseño de la interfaz gráfica
- **Versión:** 1.2 (incluye los ajustes requeridos al prototipo)
- **Fecha:** 5 de diciembre de 2026
- **Equipo:** Joel Chocho, Leonardo Sánchez, Josué Ordóñez, Diego Añazco


## Historial de versiones

*Tabla 1. Historial de versiones*

| Versión | Fecha | Descripción |
| --- | --- | --- |
| 1.0 | Sin fecha | Estándar usado para el prototipo de baja fidelidad: identidad, paleta, superficies, tipografía, controles, navegación, tablas, diálogos y criterios de consistencia. |
| 1.1 | 5 de diciembre de 2026 | Corrección de contrastes que no cumplían WCAG 2.2 AA, tabla de tokens con valores exactos, tipografía y escala de espaciado concretas, puntos de quiebre, estados de interacción, estados de negocio, catálogo de componentes y guía para montarlo en Figma. |
| 1.2 | 5 de diciembre de 2026 | Valores exactos por componente y estado, ajustes requeridos al prototipo desplegado, tabla de usar y no usar, lista de verificación de pantallas y referencia CSS. El hover del botón principal deja de aclararse para no bajar el contraste. |


## 1. Introducción


### 1.1 Propósito

Este estándar fija las reglas visuales y de interacción de todas las pantallas de GearTrace. Sirve de base para el diseño de la interfaz gráfica del DDS (bocetos de los casos de uso de negocio), para el montaje de la biblioteca de componentes en Figma y para la implementación de las vistas `VistaX` del patrón MVC/MBC.


### 1.2 Alcance

Aplica a la aplicación web (escritorio, tableta y móvil) de los seis módulos: Inventario y almacén (INV), Vehículos y servicio técnico (SER), Proveedores y abastecimiento (ABA), Facturación (FIN), Gestión de clientes (CLI) y Usuarios y seguridad (SEG). No cubre la apariencia física de la tira LED de la maqueta Pick-to-Light ni la interfaz de voz, que se describen en las interfaces con otros sistemas del DDS. Sí cubre cómo se representa en pantalla el estado del indicador LED.


### 1.3 Referencias

- Especificación de Requisitos de Software de GearTrace (IEEE 830), versión del 4 de diciembre de 2026.
- Documento de Diseño de Software de GearTrace (IEEE 1016-2009), sección de diseño de la interfaz gráfica.
- W3C, Web Content Accessibility Guidelines (WCAG) 2.2, nivel AA: criterios 1.4.1, 1.4.3, 1.4.11, 2.4.7, 2.5.8.
- Paleta de colores de Tailwind CSS (escalas slate, orange, emerald, red, amber, sky, indigo), de donde provienen los nombres de clase de referencia.


### 1.4 Convenciones

- **Token:** nombre único de un valor de diseño (color, radio, sombra, espacio o estilo de texto). Se escribe con barras, por ejemplo `color/texto/secundario`, igual que una variable de Figma. En CSS se escribe con guiones y el prefijo gt, por ejemplo `--gt-texto-secundario`.
- **Clase de referencia:** nombre de la clase de utilidad o de componente (`glass`, `btn-primary`, `brand-500`) que usa el prototipo. Se conserva para que el prototipo, Figma y el código hablen el mismo idioma.
- **Contraste:** relación de luminancia según WCAG. El mínimo es 4,5:1 para texto normal, 3:1 para texto grande (24 px, o 18,66 px en negrita) y 3:1 para bordes de controles, iconos informativos e indicadores de foco.
- Las medidas se dan en píxeles (px) de diseño a densidad 1x.


## 2. Identidad visual

GearTrace usa una interfaz oscura, técnica y moderna, inspirada en un taller inteligente. Combina superficies translúcidas tipo vidrio (glassmorphism), un fondo profundo con luces ambientales y acentos naranja. La información operativa (códigos, existencias, estados y montos) siempre tiene prioridad sobre la decoración.

Principios de diseño:

1. **El dato primero.** Cada pantalla responde a un caso de uso de negocio; la acción principal queda junto al dato que modifica.
2. **Un solo acento.** El naranja identifica la marca, el foco del teclado y la acción principal de cada contexto. No se usa como decoración.
3. **Color con significado y con texto.** Verde, ámbar, rojo y celeste comunican resultados y estados, siempre acompañados de una etiqueta o un icono.
4. **Profundidad por capas.** Las superficies se distinguen por opacidad, borde y desenfoque, no por bloques opacos de colores distintos.
5. **Legible para todos.** Todo texto e indicador cumple WCAG 2.2 AA sobre la superficie en que se muestra.


## 3. Tokens de color

La tabla 2 reúne todos los colores permitidos. El contraste se midió sobre el fondo base `#020617`; sobre la superficie `glass` es entre 5 % y 7 % menor, y la columna indica cuándo eso cambia el uso permitido. No se deben usar colores fuera de esta tabla.

*Tabla 2. Tokens de color*

| Token | Valor | Clase de referencia | Uso | Contraste sobre fondo base |
| --- | --- | --- | --- | --- |
| color/fondo/base | #020617 | slate-950 | Fondo de la aplicación (parte inferior del degradado) | No aplica |
| color/fondo/superior | #0B1120 | (propio) | Parte superior del degradado de fondo | No aplica |
| color/superficie/vidrio | #0F172A al 60 % | slate-900/60 | Paneles y tarjetas (`glass`) | No aplica |
| color/superficie/vidrio-fuerte | #0F172A al 85 % | slate-900/85 | Modales, cajón lateral, menús (`glass-strong`) | No aplica |
| color/texto/principal | #FFFFFF | white | Títulos, datos y texto de botones | 20,2:1 |
| color/texto/cuerpo | #E2E8F0 | slate-200 | Texto corrido y celdas de tabla | 16,4:1 |
| color/texto/secundario | #CBD5E1 | slate-300 | Etiquetas de campo, subtítulos | 13,6:1 |
| color/texto/auxiliar | #94A3B8 | slate-400 | Ayuda, metadatos, placeholder, encabezados de tabla | 7,9:1 |
| color/texto/inactivo | #64748B | slate-500 | Solo texto deshabilitado y bordes de campo; nunca información necesaria | 4,2:1 (no apto para texto activo) |
| color/marca/500 | #F97316 | brand-500 | Anillo de foco, iconos de navegación activa, indicador lateral, gráficos | 7,2:1 |
| color/marca/400 | #FB923C | brand-400 | Borde de campo con foco, enlaces | 8,9:1 |
| color/marca/300 | #FDBA74 | brand-300 | Texto e iconos de acento sobre vidrio | 12,0:1 |
| color/marca/600 | #EA580C | brand-600 | Solo gráficos; nunca fondo de texto blanco ni del botón principal | Blanco encima: 3,6:1 (no apto para texto de botón) |
| color/marca/700 | #C2410C | brand-700 | Fondo del botón principal (inicio del degradado) | Blanco encima: 5,2:1 |
| color/marca/800 | #9A3412 | brand-800 | Fondo del botón principal (fin del degradado) | Blanco encima: 7,3:1 |
| color/estado/exito | #34D399 (texto #6EE7B7) | emerald-400 / emerald-300 | Confirmaciones, estados concluidos o disponibles | 10,5:1 / 13,2:1 |
| color/estado/advertencia | #FBBF24 (texto #FCD34D) | amber-400 / amber-300 | Stock bajo, pendientes, en espera (nuevo) | 12,1:1 / 14,0:1 |
| color/estado/error | #F87171 (texto #FCA5A5) | red-400 / red-300 | Errores, rechazos y acciones destructivas | 7,3:1 / 10,6:1 |
| color/estado/info | #38BDF8 (texto #7DD3FC) | sky-400 / sky-300 | Información, estados en curso (nuevo como estado) | 9,4:1 / 12,1:1 |
| color/estado/peligro-fondo | #B91C1C | red-700 | Fondo del botón destructivo (texto blanco) | Blanco encima: 6,5:1 |
| color/ambiente/cielo | #38BDF8 al 10 % | sky-400/10 | Luz radial superior derecha del fondo | Decorativo |
| color/ambiente/indigo | #6366F1 al 10 % | indigo-500/10 | Luz radial inferior del fondo | Decorativo |
| color/ambiente/naranja | #F97316 al 12 % | brand-500/12 | Luz radial superior izquierda del fondo | Decorativo |
| color/borde/sutil | #FFFFFF al 10 % | white/10 | Borde de paneles y tarjetas (decorativo) | 1,3:1 (solo decorativo) |
| color/borde/divisor | #FFFFFF al 5 % | white/5 | Divisores de filas y secciones | Decorativo |
| color/borde/control | #64748B | slate-500 | Borde de campos, casillas y selectores | 4,0:1 sobre vidrio (cumple 3:1) |

**Fondo de la aplicación.** Degradado lineal vertical de `color/fondo/superior` a `color/fondo/base`, con exactamente tres luces radiales: naranja #F97316 al 12 % centrada en la esquina superior izquierda (0 %, 0 %), celeste #38BDF8 al 10 % en la esquina superior derecha (100 %, 0 %) e índigo #6366F1 al 10 % abajo al centro (50 %, 100 %). Cada luz es un degradado radial circular de 600 px de radio que se desvanece a transparente al 70 %. Las luces son fijas al desplazarse (background-attachment: fixed), no se tapan con fondos opacos y no se agregan otras luces ni manchas de color detrás de tarjetas (código en la sección 18).


## 4. Tipografía

Familia principal: **Inter** (licencia SIL OFL, disponible en Google Fonts y en Figma). Familia para códigos: **JetBrains Mono** (OFL), usada en códigos de artículo, placas, números de orden `OT-YYYY-NNN`, números de comprobante y montos alineados. Respaldo: `system-ui, sans-serif` y `ui-monospace, monospace`. Las cifras de tablas y KPI usan números tabulares (`font-variant-numeric: tabular-nums`).

*Tabla 3. Escala tipográfica*

| Estilo (token) | Tamaño / interlineado | Peso | Color | Uso |
| --- | --- | --- | --- | --- |
| texto/titulo-pagina | 24/32 px (móvil 20/28) | Semibold 600 | texto/principal | Título de la página en el encabezado; si se trunca, el texto completo va en el atributo title |
| texto/titulo-tarjeta | 18/28 px | Semibold 600 | texto/principal | Título de panel, tarjeta o diálogo |
| texto/titulo-seccion | 12/16 px, mayúsculas, espaciado 0,08 em | Semibold 600 | texto/auxiliar | Rótulos de grupo en formularios y navegación |
| texto/cuerpo | 14/20 px | Regular 400 | texto/cuerpo | Texto general y celdas de tabla (tamaño mínimo para información) |
| texto/cuerpo-grande | 16/24 px | Regular 400 | texto/cuerpo | Texto de campos en móvil (evita el zoom automático) y mensajes |
| texto/etiqueta | 14/20 px | Medium 500 | texto/secundario | Etiquetas de campo y de botón |
| texto/ayuda | 12/16 px | Regular 400 | texto/auxiliar | Ayuda bajo el campo, metadatos, fecha de actualización |
| texto/encabezado-tabla | 12/16 px, mayúsculas, espaciado 0,05 em | Semibold 600 | texto/auxiliar | Encabezados de columna |
| texto/kpi | 30/36 px, tabulares | Semibold 600 | texto/principal | Cifras destacadas en tarjetas de indicadores |
| texto/codigo | 13/20 px JetBrains Mono | Medium 500 | texto/cuerpo | Códigos, placas y números de documento |


## 5. Espaciado, radios, sombras y superficies


### 5.1 Escala de espaciado

Base de 4 px. Solo se usan los valores de la tabla 4; «separación consistente» significa usar siempre el mismo token para la misma relación.

*Tabla 4. Escala de espaciado*

| Token | Valor | Clase | Uso típico |
| --- | --- | --- | --- |
| espacio/1 | 4 px | 1 | Entre icono y texto pequeño |
| espacio/2 | 8 px | 2 | Entre icono y texto de botón; entre etiqueta y campo |
| espacio/3 | 12 px | 3 | Relleno horizontal de insignias y filas compactas; separación entre botones |
| espacio/4 | 16 px | 4 | Relleno de controles y de paneles en móvil; separación entre campos |
| espacio/6 | 24 px | 6 | Relleno de paneles en escritorio; separación entre tarjetas |
| espacio/8 | 32 px | 8 | Separación entre secciones de una página |
| espacio/12 | 48 px | 12 | Margen superior de estados vacíos y de error |


### 5.2 Radios

*Tabla 5. Radios de esquina*

| Token | Valor | Clase | Uso |
| --- | --- | --- | --- |
| radio/sm | 6 px | rounded-md | Casillas de verificación, código en línea |
| radio/md | 8 px | rounded-lg | Filas internas, menús contextuales, tooltips |
| radio/control | 12 px | rounded-xl | Botones, campos, selectores, alertas |
| radio/panel | 16 px | rounded-2xl | Paneles, tarjetas, modales y cajón lateral |
| radio/pildora | 9999 px | rounded-full | Insignias de estado, avatares, interruptores |


### 5.3 Sombras y foco

*Tabla 6. Sombras y anillo de foco*

| Token | Valor CSS | Uso |
| --- | --- | --- |
| sombra/panel | 0 8px 32px rgba(0,0,0,0.35) | Paneles y tarjetas |
| sombra/elevada | 0 24px 64px rgba(0,0,0,0.50) | Modales, cajón lateral y menús |
| sombra/acento | 0 8px 24px rgba(249,115,22,0.30) | Botón principal |
| sombra/hover | 0 12px 40px rgba(0,0,0,0.45) | Tarjeta interactiva en hover |
| anillo/foco | 0 0 0 2px #020617, 0 0 0 4px #F97316 | Foco de teclado en todo control (contraste 7,2:1) |


### 5.4 Superficies

Cada superficie queda definida por cinco valores, de modo que se reproduce igual en Figma (relleno, trazo, desenfoque de fondo y sombra) y en CSS.

*Tabla 7. Superficies*

| Superficie (clase) | Relleno | Borde | Desenfoque | Sombra | Uso |
| --- | --- | --- | --- | --- | --- |
| glass | #0F172A al 60 % | white/10, 1 px | 16 px | sombra/panel | Paneles y tarjetas |
| glass-strong | #0F172A al 85 % | white/12, 1 px | 24 px | sombra/elevada | Modales, cajón, menús desplegables |
| glass-inset | white al 3 % | white/5, 1 px | Ninguno | Ninguna | Filas y bloques anidados dentro de una tarjeta |
| glass-hover | white al 6 % | white/15, 1 px | Hereda | sombra/hover y elevación de 1 px | Estado hover de tarjetas y filas interactivas |
| glass-overlay | #020617 al 70 % | Ninguno | 4 px | Ninguna | Capa detrás de modales y del cajón móvil |
| glass-input | #020617 al 40 % | color/borde/control, 1 px | Ninguno | Ninguna | Campos de texto, selectores y áreas de texto |

Si el navegador no admite `backdrop-filter`, o el usuario pidió reducir transparencias (`prefers-reduced-transparency`), las superficies usan su relleno sin transparencia (`#0F172A`). No se combinan a mano fondos `bg-slate-800/xx` con bordes `border-slate-700`.


## 6. Retícula y adaptación a pantallas

*Tabla 8. Puntos de quiebre y retícula*

| Rango | Ancho | Marco de Figma | Columnas / medianil / margen | Navegación |
| --- | --- | --- | --- | --- |
| Móvil | menos de 640 px | 390 × 844 | 4 / 16 px / 16 px | Cajón deslizable desde la izquierda con capa glass-overlay |
| Tableta | 640 a 1023 px (sm, md) | 768 × 1024 | 8 / 16 px / 24 px | Cajón deslizable |
| Escritorio | 1024 a 1279 px (lg) | 1280 × 800 | 12 / 24 px / 32 px | Barra lateral fija de 256 px |
| Escritorio amplio | 1280 px o más (xl) | 1440 × 900 | 12 / 24 px / 32 px; contenido máximo 1280 px | Barra lateral fija de 256 px |

- El encabezado mide 64 px de alto, es fijo y muestra la sección, el título de la página y, desde 768 px, el usuario y su rol. El contenido lleva un margen superior igual al alto del encabezado para que nunca quede tapado.
- El cajón móvil se cierra con un botón visible «Cerrar menú», con la tecla Escape y tocando la capa oscura; el foco vuelve al botón que lo abrió.
- Áreas táctiles de al menos 44 × 44 px en móvil y tableta (WCAG 2.5.8 exige 24 px como mínimo; se adopta 44 px por uso en taller, con guantes o prisa).
- Tablas en menos de 768 px: se ocultan las columnas complementarias (marcadas como tales en el catálogo de cada pantalla) y la fila se puede abrir para ver el detalle. Las acciones de la fila siempre quedan visibles. Si una tabla no puede reducirse, se desplaza en horizontal dentro de su panel con la primera columna fija.
- El efecto hover no se usa como única forma de descubrir una acción, porque en pantallas táctiles no existe.


## 7. Estados de interacción

Todo control interactivo diseña y prueba los estados de la tabla 9. En Figma, cada estado es una variante del componente.

*Tabla 9. Estados de interacción*

| Estado | Tratamiento visual | Notas |
| --- | --- | --- |
| Reposo | Valores base del componente |  |
| Hover | Valor exacto por componente en la tabla 13; transición de 150 ms | Solo con puntero; no aplica en táctil |
| Foco de teclado | anillo/foco (2 px de separación oscura y 2 px naranja) | Se muestra con :focus-visible; nunca se elimina el contorno sin reemplazo |
| Presionado | Valor exacto por componente en la tabla 13; escala 0,98 |  |
| Deshabilitado | Opacidad 50 %, texto color/texto/inactivo, sin sombra, cursor no permitido | Se explica el motivo con texto de ayuda cuando no es obvio |
| Cargando | Indicador giratorio de 16 px más el texto de la acción en gerundio («Guardando…»); el control queda deshabilitado | aria-busy="true" en la región que se actualiza |
| Error (campos) | Borde red-400, icono de alerta y mensaje en red-300 bajo el campo | El mensaje dice qué pasó y cómo corregirlo; se enlaza con aria-describedby |
| Éxito (campos) | Borde emerald-400 solo tras validar en el servidor | Opcional; no sustituye al mensaje de confirmación |
| Seleccionado | Fondo brand-500 al 10 % y barra lateral naranja de 3 px | Filas de tabla y elementos de lista |
| Activo (navegación) | Fondo brand-500 al 15 %, texto blanco, icono brand-300 e indicador lateral brand-500 | aria-current="page" |

Movimiento: transiciones de 150 ms (controles) y 200 ms (modales y cajón) con curva `ease-out`. Con `prefers-reduced-motion` se eliminan desplazamientos, escalas y pulsos, y solo se conservan cambios de opacidad.


## 8. Estados de negocio

Los estados de las entidades del dominio se muestran con el componente Insignia de estado (sección 9). Cada insignia lleva siempre el texto del estado y un icono; el color refuerza, no sustituye. Los valores provienen de la ERS y de las máquinas de estado del DDS.

*Tabla 10. Correspondencia entre estados de negocio e insignias*

| Entidad (atributo) | Valor | Variante de insignia | Icono sugerido (Lucide) |
| --- | --- | --- | --- |
| OrdenDeTrabajo.estado | En Diagnóstico | info | stethoscope |
| OrdenDeTrabajo.estado | En Proceso | marca | wrench |
| OrdenDeTrabajo.estado | En Espera de Repuestos | advertencia | clock |
| OrdenDeTrabajo.estado | Concluido | exito | circle-check |
| PedidoReposicion.estado | Generado | neutro | file-text |
| PedidoReposicion.estado | Aceptado | info | thumbs-up |
| PedidoReposicion.estado | Rechazado | error | circle-x |
| PedidoReposicion.estado | Recibido | exito | package-check |
| Comprobante.estado | Pendiente de Cobro | advertencia | hourglass |
| Comprobante.estado | Cobrado | exito | circle-check |
| Comprobante.estado | Anulado | neutro (texto tachado) | ban |
| Articulo (stockActual frente a stockMinimo) | Disponible (stockActual mayor que stockMinimo) | exito | package |
| Articulo (stockActual frente a stockMinimo) | Stock bajo (stockActual menor o igual a stockMinimo) | advertencia | triangle-alert |
| Articulo (stockActual frente a stockMinimo) | Sin stock (stockActual igual a 0) | error | package-x |

Los estados de PedidoReposicion distintos de «Generado» son los propuestos en el DDS y quedan sujetos a su aprobación.


## 9. Catálogo de componentes

Este catálogo es la lista de componentes que se monta en Figma (sección 11) y que se implementa como plantillas parciales de las vistas. Un componente nuevo solo se agrega a este catálogo; no se crean variantes aisladas en una pantalla.

*Tabla 11. Catálogo de componentes*

| Componente (clase) | Variantes | Estados | Reglas de uso |
| --- | --- | --- | --- |
| Botón principal (btn-primary) | Tamaños sm 32 px, md 40 px, lg 48 px; con o sin icono | Todos los de la tabla 9 | Degradado brand-700 a brand-800, texto blanco semibold y sombra/acento. Uno por contexto (página, diálogo o formulario). |
| Botón secundario (btn-secondary) | sm, md, lg; con o sin icono | Todos | Superficie glass, borde white/10, texto blanco. Para acciones de negocio adicionales, con icono en brand-300. |
| Botón fantasma (btn-ghost) | sm, md; solo icono | Todos | Sin fondo ni borde; para acciones de fila y barras de herramientas. Si es solo icono, lleva aria-label y tooltip. |
| Botón destructivo (btn-danger) | sm, md | Todos | Fondo red-700, texto blanco. Siempre pide confirmación en un diálogo. |
| Campo de texto (glass-input) | Con etiqueta, ayuda, prefijo o sufijo (por ejemplo «$» o «km»), de solo lectura | Reposo, foco, error, deshabilitado | Alto 40 px (44 px en móvil); etiqueta siempre visible encima (el placeholder no sustituye a la etiqueta); placeholder en slate-400. |
| Área de texto | Con contador de caracteres | Igual que el campo | Mínimo 3 líneas; crece hasta 8 y luego se desplaza. |
| Selector (select) | Simple, con búsqueda | Igual que el campo | Mismas medidas que el campo; flecha a la derecha. |
| Casilla, opción e interruptor | Casilla, opción única, interruptor | Marcado, sin marcar, indeterminado (casilla), foco, deshabilitado | Borde color/borde/control; marcado en brand-500 con marca blanca. Toda la etiqueta es área de clic. |
| Campo de búsqueda | Con botón «Buscar» o búsqueda al escribir | Reposo, foco, cargando | Icono de lupa a la izquierda y botón para limpiar. Usado en búsqueda por placa o por código de artículo. |
| Selector de fecha | Fecha, rango | Igual que el campo | Formato dd/mm/aaaa. |
| Tabla de datos | Compacta (filas de 44 px) y cómoda (56 px); con selección | Fila: reposo, hover, seleccionada; tabla: cargando, vacía, error | Encabezados texto/encabezado-tabla, divisores white/5, números alineados a la derecha, códigos en texto/codigo. Orden indicado con flecha y aria-sort. |
| Paginación | Completa y compacta (móvil) | Página actual, deshabilitada | Muestra «Mostrando 1–20 de 135». |
| Insignia de estado | neutro, marca, info, exito, advertencia, error | Estática | Píldora de 24 px; fondo del color al 15 %, borde al 30 %, texto en el tono 300 con icono de 14 px (tabla 10). |
| Alerta en línea | info, exito, advertencia, error | Con o sin acción y botón de cierre | Dentro del flujo de la página, sobre el contenido afectado. Usada para excepciones de los casos de uso (por ejemplo «La OT debe estar en estado Concluido»). |
| Notificación emergente (toast) | info, exito, advertencia, error | Entrada, salida | Esquina inferior derecha (superior en móvil); se cierra sola a los 5 s, salvo los errores. role="status" o role="alert". |
| Centro de alertas | Lista de alertas con contador | Sin leer, leída | Campana en el encabezado con contador; reúne las alertas internas de la aplicación (por ejemplo stock bajo). No hay avisos por correo. |
| Panel y tarjeta (glass) | Con encabezado, con pie de acciones, interactiva | Reposo, hover (si es interactiva) | Relleno de 24 px desde 640 px de ancho y de 16 px por debajo de 640 px; título texto/titulo-tarjeta. |
| Tarjeta de indicador (KPI) | Con variación, con icono | Cargando | Cifra texto/kpi, rótulo texto/ayuda. Para el panel de inicio de cada rol. |
| Diálogo modal | Informativo, de formulario, de confirmación | Abierto, procesando | Capa glass-overlay y contenedor glass-strong de ancho 480 o 640 px; alto máximo 90 % de la ventana con cuerpo desplazable; título, contenido y pie con acciones (principal a la derecha). Se cierra con «Cancelar» o Escape; el clic fuera solo cierra los informativos; con cambios sin guardar pide confirmación y mientras procesa no se cierra. |
| Cajón lateral (drawer) | Navegación móvil, detalle de registro | Abierto, cerrado | glass-strong; ancho 320 px (100 % en móvil). |
| Barra de navegación lateral | Expandida 256 px | Elemento: reposo, hover, activo | Agrupa por módulo con texto/titulo-seccion. Solo muestra los módulos permitidos al rol del usuario. |
| Encabezado de aplicación | Escritorio y móvil |  | 64 px; botón de menú (móvil), ruta de sección, título, centro de alertas y menú de usuario. |
| Pestañas | Subrayado | Reposo, hover, activa, foco | Pestaña activa con texto blanco y línea brand-500 de 2 px. |
| Estado vacío | Sin datos, sin resultados de búsqueda |  | Icono de 48 px, título, explicación y, si corresponde, una acción. |
| Estado de carga | Esqueleto de tabla y de tarjeta; indicador giratorio |  | Esqueleto con pulso suave (sin pulso si se reduce el movimiento). |
| Estado de error | Error de carga, sin conexión |  | Explica la causa y ofrece «Reintentar». |
| Indicador de posición LED | 5 posiciones de la maqueta | Apagada, encendida, sin conexión | Representa en pantalla la posición física iluminada al localizar un artículo. La posición encendida muestra una muestra circular con el colorHex enviado, con contorno blanco y el texto «Posición N encendida». Sin conexión: insignia error «Indicador LED no disponible» y la ubicación se sigue mostrando en texto. |
| Estado del dispositivo | Raspberry Pi conectada o desconectada | Conectado, sin conexión, comprobando | Punto de 8 px con texto (exito o error) en el encabezado de las pantallas de almacén. |
| Información de ubicación | Bodega, estante, posición |  | Tarjeta con la ubicación exacta del artículo en texto/codigo grande, usada en la localización de artículos. |


## 10. Accesibilidad

Criterios verificables que se revisan en cada pantalla antes de darla por terminada:

1. Texto normal con contraste de 4,5:1 o más y texto grande con 3:1 o más sobre la superficie real (no solo sobre el fondo base).
2. Bordes de controles, iconos informativos e indicadores de foco con 3:1 o más.
3. Ningún estado, error o disponibilidad se comunica solo con color: siempre hay texto o icono con etiqueta.
4. Todo se puede usar con teclado, en orden lógico, con foco visible; los diálogos atrapan el foco y lo devuelven al cerrarse.
5. Cada campo tiene etiqueta asociada; los errores se anuncian a lectores de pantalla.
6. Los botones de solo icono tienen nombre accesible (aria-label).
7. El texto puede ampliarse al 200 % sin perder contenido ni funciones.
8. Se respetan las preferencias de movimiento y transparencia reducidos.


## 11. Nomenclatura y trazabilidad con el diseño

Para que la interfaz gráfica sea trazable con el diagrama de clases y el diagrama de secuencia, los nombres siguen esta regla:

- Cada pantalla o marco de Figma se llama igual que su clase de vista, por ejemplo `VistaLocalizarArticulo` o `VistaRegistrarOrdenTrabajo`.
- Cada elemento de la pantalla se nombra como el atributo u operación de esa vista: campos `txt…`, selectores `cmb…`, tablas `tabla…`, etiquetas de salida `lbl…`, botones por su evento `on…Click()` y mensajes por su operación `mostrar…()`.
- Las capas de Figma usan esos mismos nombres, de modo que la tabla de campos del DDS (elemento, atributo u operación, dato de dominio) se puede comprobar directamente sobre el diseño.
- En el código, las plantillas de las vistas usan el mismo nombre en `id` o `name` del elemento HTML.


## 12. Guía para montar el estándar en Figma

1. Crear el archivo «GearTrace — Sistema de diseño» con las páginas: Portada, Fundamentos, Componentes, Pantallas por caso de uso y Archivo.
2. En Fundamentos, crear las colecciones de variables Color, Espaciado y Radio con los nombres exactos de las tablas 2, 4 y 5. Crear los estilos de texto de la tabla 3 y los estilos de efecto de la tabla 6 (sombras y desenfoque de fondo).
3. Instalar las fuentes Inter y JetBrains Mono (disponibles en Figma) y el conjunto de iconos Lucide (complemento gratuito de la comunidad).
4. En Componentes, construir cada elemento de la tabla 11 con Auto Layout y propiedades de variante para tamaño, tipo y estado (tabla 9).
5. Crear un marco de fondo reutilizable con el degradado y las tres luces ambientales; todas las pantallas lo usan como primera capa.
6. En Pantallas, crear un marco por caso de uso de negocio con el nombre de su clase de vista, en los tamaños de la tabla 8 que se necesiten para la entrega.
7. Exportar las pantallas terminadas (PNG o SVG) para el DDS y guardar el enlace del archivo de Figma como fuente del diagrama.


## 13. Cambios respecto a la versión 1.0

*Tabla 12. Hallazgos y correcciones*

| N.º | Hallazgo en la versión 1.0 | Corrección en la versión 1.1 |
| --- | --- | --- |
| 1 | El botón principal con texto blanco sobre naranja brand-500 tiene contraste 2,8:1, por debajo del 4,5:1 de WCAG AA. | El degradado del botón pasa a brand-700 → brand-800 (5,2:1 a 7,3:1). El naranja brillante se conserva en la sombra de acento, el foco y la navegación activa. |
| 2 | El texto auxiliar en slate-500 tiene 4,2:1 sobre el fondo y 4,0:1 sobre vidrio. | El texto auxiliar y el placeholder pasan a slate-400 (7,9:1). slate-500 queda solo para texto deshabilitado y bordes de campo. |
| 3 | Los campos con borde white/10 tienen 1,3:1; el borde de un control debe llegar a 3:1. | Nuevo token color/borde/control (slate-500, 4,0:1 sobre vidrio). white/10 queda para bordes decorativos de paneles. |
| 4 | Las superficies glass no tenían valores de opacidad, desenfoque ni sombra, por lo que no se podían reproducir en Figma. | Tabla 7 con relleno, borde, desenfoque y sombra de cada superficie, y respaldo opaco. |
| 5 | La paleta mezclaba hexadecimales con nombres de clase y no tenía nombres de token. | Tabla 2 con token, valor exacto, clase de referencia, uso y contraste medido. |
| 6 | No había colores de advertencia ni de información, necesarios para stock bajo, pendiente de cobro o en espera de repuestos. | Se añaden color/estado/advertencia (ámbar) y color/estado/info (celeste, ya presente como luz ambiental). |
| 7 | La tipografía no indicaba familia, tamaños ni pesos. | Inter y JetBrains Mono con escala de diez estilos (tabla 3) y números tabulares. |
| 8 | «Separación consistente» y «espacio suficiente» no eran medibles. | Escala de espaciado de base 4 px (tabla 4) y radios con token (tabla 5). |
| 9 | No había puntos de quiebre ni tamaños de marco. | Tabla 8 con rangos, retícula, marcos de Figma y comportamiento de la navegación. |
| 10 | Contradicción: el naranja se reservaba para la acción principal, pero también se pedía para «acciones generales». | Una sola acción principal naranja por contexto; las demás acciones de negocio usan el botón secundario con icono en brand-300. |
| 11 | El diálogo se cerraba con clic fuera aunque hubiera datos sin guardar. | El clic fuera solo cierra diálogos informativos; los formularios con cambios piden confirmación. |
| 12 | Faltaban estados de interacción concretos (presionado, cargando, seleccionado, error de campo). | Tabla 9 con diez estados y reglas de movimiento reducido. |
| 13 | Los estados de negocio no tenían una correspondencia de colores fija. | Tabla 10 con cada estado de la ERS y del DDS, su variante e icono. |
| 14 | Faltaban componentes: insignias, alertas, notificaciones, selectores, casillas, paginación, pestañas, KPI, estados vacíos y el indicador LED. | Catálogo de 29 componentes (tabla 11). |
| 15 | Las reglas de color estaban repetidas en las secciones 2 y 8. | Se concentran en las secciones 3 y 8. |
| 16 | No había relación entre la interfaz y las clases de diseño. | Sección 11: los marcos y capas usan los nombres de las clases VistaX y de sus atributos. |


## 14. Valores exactos por componente y estado

La tabla 13 fija el valor de cada estado de los componentes interactivos. Quien programe o diseñe una pantalla copia estos valores; no se interpretan.

*Tabla 13. Valores exactos por componente y estado*

| Componente | Reposo | Hover | Presionado | Foco | Deshabilitado |
| --- | --- | --- | --- | --- | --- |
| btn-primary | Degradado vertical #C2410C → #9A3412; texto #FFFFFF, 14/20 px, semibold; radio 12 px; sombra 0 8px 24px rgba(249,115,22,0.30) | Fondo sólido #C2410C; sombra 0 8px 24px rgba(249,115,22,0.45) | Fondo sólido #9A3412; escala 0,98 | anillo/foco | Opacidad 50 %; sin sombra |
| btn-secondary | Fondo rgba(15,23,42,0.60); borde 1 px rgba(255,255,255,0.10); texto #FFFFFF; icono #FDBA74 | Fondo rgba(255,255,255,0.06); borde rgba(255,255,255,0.15) | Fondo rgba(255,255,255,0.10); escala 0,98 | anillo/foco | Opacidad 50 % |
| btn-ghost | Fondo transparente; texto e icono #CBD5E1 | Fondo rgba(255,255,255,0.06); texto #FFFFFF | Fondo rgba(255,255,255,0.10) | anillo/foco | Opacidad 50 % |
| btn-danger | Fondo #B91C1C; texto #FFFFFF | Fondo #991B1B | Fondo #7F1D1D; escala 0,98 | anillo/foco | Opacidad 50 % |
| glass-input | Fondo rgba(2,6,23,0.40); borde 1 px #64748B; texto #FFFFFF 14/20 px (16/24 px en móvil); placeholder #94A3B8; alto 40 px (44 px en móvil); radio 12 px | Borde #94A3B8 | No aplica | Borde #FB923C y anillo/foco | Opacidad 50 %; cursor no permitido. Error: borde #F87171 y mensaje #FCA5A5 12/16 px a 4 px bajo el campo |
| Fila de tabla | Fondo transparente; divisor inferior 1 px rgba(255,255,255,0.05); alto 44 px | Fondo rgba(255,255,255,0.03) | No aplica | anillo/foco dentro de la fila | No aplica. Seleccionada: fondo rgba(249,115,22,0.10) y barra izquierda de 3 px #F97316 |
| Elemento de navegación | Texto #CBD5E1; icono #94A3B8; alto 40 px; radio 12 px | Fondo rgba(255,255,255,0.06); texto #FFFFFF | No aplica | anillo/foco | No aplica. Activo: fondo rgba(249,115,22,0.15), texto #FFFFFF, icono #FDBA74 y barra izquierda de 3 px #F97316 |

El hover del botón principal no usa #EA580C: con texto blanco da 3,6:1 y el texto del botón (14 px) necesita 4,5:1. La respuesta al hover se da con la sombra naranja más intensa.


## 15. Ajustes requeridos al prototipo

Revisión del prototipo desplegado (https://gear-trace.vercel.app/dashboard) del 5 de diciembre de 2026. Cada fila es un cambio que hay que hacer en el código del prototipo para que cumpla este estándar.

*Tabla 14. Ajustes requeridos al prototipo*

| N.º | Elemento | Encontrado en el prototipo | Valor requerido | Motivo |
| --- | --- | --- | --- | --- |
| 1 | Botón principal (reposo) | Degradado #FB923C → #EA580C con texto blanco (contraste de 2,3:1 a 3,6:1) | Degradado vertical #C2410C → #9A3412, texto #FFFFFF semibold, sombra 0 8px 24px rgba(249,115,22,0.30) | WCAG 1.4.3 exige 4,5:1 (queda entre 5,2:1 y 7,3:1) |
| 2 | Botón principal (hover y presionado) | Se aclara hacia el naranja brillante | Hover: fondo sólido #C2410C y sombra rgba(249,115,22,0.45). Presionado: #9A3412 y escala 0,98 | El hover no puede bajar el contraste |
| 3 | Uso del naranja brillante | Como fondo del botón principal | #F97316 y #FB923C solo en la sombra del botón, el anillo de foco, el borde del campo con foco y el indicador de navegación activa | Un solo acento con contraste suficiente |
| 4 | Borde de los campos | rgba(255,255,255,0.10), contraste 1,3:1 | 1 px sólido #64748B (4,0:1); con foco #FB923C y anillo/foco | WCAG 1.4.11 exige 3:1 en bordes de controles |
| 5 | Etiquetas de los campos | No siempre visibles; el placeholder hace de etiqueta | Elemento label visible encima de cada campo, 14/20 px medium #CBD5E1, a 8 px del campo; el placeholder solo muestra un ejemplo en #94A3B8 | WCAG 3.3.2; el placeholder desaparece al escribir |
| 6 | Mensajes de error | Globo nativo de validación del navegador | Formulario con novalidate; campo con borde #F87171, aria-invalid="true" y aria-describedby; mensaje propio 12/16 px #FCA5A5 a 4 px bajo el campo, con icono de alerta | Aspecto consistente y mensaje legible y anunciado |
| 7 | Luces ambientales del fondo | Naranja arriba a la derecha al 32 %, celeste abajo a la izquierda al 18 %, índigo al centro al 12 % y una mancha naranja detrás de la tarjeta | Naranja #F97316 al 12 % arriba a la izquierda, celeste #38BDF8 al 10 % arriba a la derecha, índigo #6366F1 al 10 % abajo al centro; sin mancha detrás de tarjetas | Las luces son ambientales y no compiten con el contenido |
| 8 | Tarjeta (glass) | Fondo slate-900 al 75 % y desenfoque de 40 px | Fondo rgba(15,23,42,0.60), backdrop-filter: blur(16px), borde 1 px rgba(255,255,255,0.10), radio 16 px, sombra 0 8px 32px rgba(0,0,0,0.35) | Tabla 7 |
| 9 | Relleno de la tarjeta en móvil | 40 px | 16 px por debajo de 640 px de ancho; 24 px desde 640 px | En 390 px de ancho, 40 px por lado deja muy poco espacio al contenido |


## 16. Usar y no usar

*Tabla 15. Usar y no usar*

| Tema | Usar | No usar |
| --- | --- | --- |
| Botón principal | Un solo btn-primary por contexto, con degradado #C2410C → #9A3412 | Texto blanco sobre #F97316, #FB923C o #EA580C; dos botones principales juntos |
| Texto | #FFFFFF, #E2E8F0, #CBD5E1 o #94A3B8 según la tabla 2 | #64748B o más oscuro para información (solo para deshabilitados) |
| Bordes de controles | 1 px #64748B; #FB923C con foco; #F87171 con error | rgba(255,255,255,0.10) en campos, casillas o selectores |
| Etiquetas | label visible encima del campo | El placeholder como única etiqueta |
| Errores | Mensaje propio bajo el campo y alerta en línea | Globo nativo del navegador o ventanas alert() |
| Superficies | glass, glass-strong, glass-inset, glass-overlay y glass-input con los valores de la tabla 7 | bg-slate-800/xx con border-slate-700, u otras opacidades y desenfoques |
| Fondo | Las tres luces de la sección 3, con su posición e intensidad | Luces adicionales, manchas detrás de tarjetas o intensidades mayores al 12 % |
| Estados | Insignia con texto e icono (tabla 10) | Solo color, o un punto de color sin texto |
| Colores | Tokens de la tabla 2 (variables --gt-) | Hexadecimales sueltos o colores fuera de la tabla |
| Espaciado | 4, 8, 12, 16, 24, 32 o 48 px | Valores fuera de la escala, como 10, 20 o 40 px |
| Tipografía | Inter; 14 px como mínimo para información; 12 px solo para ayuda y encabezados de tabla | Otras familias; texto informativo menor de 14 px |
| Iconos | Lucide de 16 o 20 px, junto a una etiqueta o con aria-label | Iconos sin nombre accesible o como único indicador de una acción |
| Diálogos | Cierre con «Cancelar» o Escape; confirmación si hay cambios sin guardar | Cerrar con clic fuera un formulario con cambios |


## 17. Lista de verificación de pantallas

Antes de dar por terminada una pantalla, en Figma o en el código, se comprueba cada punto. El contraste se mide con el inspector del navegador (herramientas de desarrollo, selector de color) o con WebAIM Contrast Checker.

- [ ] El fondo tiene solo las tres luces de la sección 3, con su posición e intensidad, y nada de color detrás de las tarjetas.
- [ ] Hay como máximo un btn-primary visible por contexto, con degradado #C2410C → #9A3412, y su hover no se aclara.
- [ ] Ningún texto blanco está sobre #F97316, #FB923C o #EA580C.
- [ ] Todo texto informativo es #94A3B8 o más claro; #64748B solo aparece en elementos deshabilitados.
- [ ] Cada campo tiene label visible encima y borde 1 px #64748B; con foco, borde #FB923C y anillo naranja.
- [ ] Al enviar un formulario con errores no aparece el globo del navegador: aparecen el borde #F87171 y el mensaje #FCA5A5 bajo el campo.
- [ ] Las tarjetas usan rgba(15,23,42,0.60), desenfoque de 16 px, borde rgba(255,255,255,0.10) y radio de 16 px.
- [ ] El relleno de las tarjetas es de 24 px desde 640 px de ancho y de 16 px por debajo.
- [ ] Todos los espacios pertenecen a la escala 4, 8, 12, 16, 24, 32 y 48 px.
- [ ] Los estados de negocio usan la insignia de la tabla 10, con texto e icono.
- [ ] Recorriendo con Tab, todo control recibe foco con el anillo naranja, en orden lógico.
- [ ] A 390 px de ancho no hay desplazamiento horizontal de la página y las acciones de las tablas siguen visibles.
- [ ] En móvil, las áreas táctiles miden al menos 44 × 44 px.
- [ ] Con zoom al 200 % no se pierde contenido ni funciones.
- [ ] Los nombres de marcos y capas (Figma) y los id o name (HTML) coinciden con los atributos de la VistaX del caso de uso.


## 18. Referencia CSS

Código de referencia con los valores de este estándar. El prototipo debe producir el mismo resultado, aunque use clases de utilidad.

```css
:root {
  --gt-fondo-base: #020617;  --gt-fondo-superior: #0B1120;
  --gt-texto-principal: #FFFFFF;  --gt-texto-cuerpo: #E2E8F0;
  --gt-texto-secundario: #CBD5E1;  --gt-texto-auxiliar: #94A3B8;
  --gt-texto-inactivo: #64748B;
  --gt-marca-300: #FDBA74;  --gt-marca-400: #FB923C;  --gt-marca-500: #F97316;
  --gt-marca-700: #C2410C;  --gt-marca-800: #9A3412;
  --gt-exito: #34D399;  --gt-advertencia: #FBBF24;
  --gt-error: #F87171;  --gt-error-texto: #FCA5A5;  --gt-info: #38BDF8;
  --gt-borde-control: #64748B;  --gt-borde-sutil: rgba(255,255,255,0.10);
  --gt-radio-control: 12px;  --gt-radio-panel: 16px;
  --gt-anillo-foco: 0 0 0 2px #020617, 0 0 0 4px #F97316;
}
body {
  background:
    radial-gradient(circle 600px at 0% 0%, rgba(249,115,22,0.12), transparent 70%),
    radial-gradient(circle 600px at 100% 0%, rgba(56,189,248,0.10), transparent 70%),
    radial-gradient(circle 600px at 50% 100%, rgba(99,102,241,0.10), transparent 70%),
    linear-gradient(180deg, #0B1120, #020617);
  background-attachment: fixed;
  color: var(--gt-texto-cuerpo);
  font: 400 14px/20px Inter, system-ui, sans-serif;
}
.glass {
  background: rgba(15,23,42,0.60);
  backdrop-filter: blur(16px);
  border: 1px solid var(--gt-borde-sutil);
  border-radius: var(--gt-radio-panel);
  box-shadow: 0 8px 32px rgba(0,0,0,0.35);
  padding: 24px;
}
@media (max-width: 639px) { .glass { padding: 16px; } }
.btn-primary {
  background: linear-gradient(180deg, #C2410C, #9A3412);
  color: #FFFFFF;  font-weight: 600;
  border-radius: var(--gt-radio-control);
  box-shadow: 0 8px 24px rgba(249,115,22,0.30);
}
.btn-primary:hover { background: #C2410C; box-shadow: 0 8px 24px rgba(249,115,22,0.45); }
.btn-primary:active { background: #9A3412; transform: scale(0.98); }
.glass-input {
  background: rgba(2,6,23,0.40);
  border: 1px solid var(--gt-borde-control);
  border-radius: var(--gt-radio-control);
  color: #FFFFFF;  height: 40px;  padding: 0 12px;
}
.glass-input::placeholder { color: #94A3B8; }
.glass-input:focus-visible { border-color: #FB923C; outline: none; box-shadow: var(--gt-anillo-foco); }
.glass-input[aria-invalid="true"] { border-color: #F87171; }
.campo-error { color: #FCA5A5; font-size: 12px; line-height: 16px; margin-top: 4px; }
:focus-visible { outline: none; box-shadow: var(--gt-anillo-foco); }
@media (max-width: 639px) { .glass-input { height: 44px; font-size: 16px; } }
```

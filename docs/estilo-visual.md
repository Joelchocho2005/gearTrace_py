# Estilo visual que manda en el código

Decisión del grupo (2026-12-07): pantallas simples, "como hechas por personas", con la paleta básica. Esto prevalece sobre las partes de `estandar-diseno-visual-v1.2.md` que hablan de vidrio, translucidez, degradados, sombras de color, neón o colores de estado (verde, ámbar, rojo, celeste).

## Paleta (únicos colores permitidos)
| Token | Hex | Uso |
|---|---|---|
| base | #020617 | fondo de la aplicación |
| superficie | #0F172A | paneles, tarjetas, barra lateral, avisos |
| control | #64748B | bordes de campos, bordes de avisos |
| auxiliar | #94A3B8 | texto de ayuda, placeholder, encabezados de tabla |
| secundario | #CBD5E1 | etiquetas de campo, subtítulos |
| cuerpo | #E2E8F0 | texto corrido y celdas |
| principal | #FFFFFF | títulos, datos, texto de botones |
| naranja 500 | #F97316 | acento: foco, ítem activo del menú, LED encendido |
| naranja 700 | #C2410C | botón principal (fondo) |
| naranja 800 | #9A3412 | botón principal presionado |

Reglas
- Sin degradados, sin vidrio, sin sombras de color, sin translúcidos.
- Avisos y errores: fondo #0F172A, borde 1 px #64748B, texto blanco; el tipo de aviso se distingue por el texto o un icono, no por color.
- Hover del botón principal: mismo #C2410C (no aclarar; blanco sobre #EA580C no cumple contraste).
- Foco visible: contorno 2 px #F97316.
- Fuente: Inter (texto) y JetBrains Mono (códigos como OT-2026-001); escala, espaciado base de 4 px y radios según `estandar-diseno-visual-v1.2.md` secciones 4 y 5.
- Contraste WCAG 2.2 AA; objetivos táctiles ≥ 24 px; responsive desde 320 px (secciones 6 y 10 del estándar).
- Escribir todo el CSS en `geartrace_web/static/css/geartrace.css` con variables `--gt-...`.

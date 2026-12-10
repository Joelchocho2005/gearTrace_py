# Fase 8 (opcional) · Resto de casos de uso del diagrama

Úsala solo cuando las fases 1 a 7 estén listas. Se repite una vez por módulo cambiando la sigla.

---

Fase 8 de GearTrace para el módulo **INV** (cambia por SER, ABA, FIN, CLI o SEG). Lee `CLAUDE.md`, la sección del módulo en `docs/clases-por-modulo.md` y `PENDIENTES.md`. Para el comportamiento, usa los RF del módulo en la ERS; si no tienes el texto de un RF o falta un dato, pregunta y anótalo, no lo inventes. Muéstrame la lista de CU que vas a implementar y un plan corto antes de programar.

Objetivo: implementar los casos de uso del módulo que aún tienen `NotImplementedError`, con el mismo patrón de las fases 3 y 4 (Controlador orquesta, ruta sin lógica, Vista con atributos = controles, respuesta con `"vista"`).

Reglas: estilo de `docs/estilo-visual.md` aunque no haya diseño en Penpot; las Vistas nuevas van al cliente que corresponda según `CLAUDE.md` sección 3 (FIN al escritorio, CLI del cliente a la PWA, el resto a la web del taller); reutiliza controladores de otros módulos solo a través de las dependencias dibujadas; para SER-09/10 usa SSE con HTMX (RNF-PER-03, < 1,5 s); para los Agentes Tiempo activa los disparos preparados en la fase 5.

Listo cuando
- Ningún método del módulo lanza `NotImplementedError`.
- Cada CU nuevo tiene al menos una prueba de API y una de GUI.
- `pytest -q` pasa completo.

Al terminar: commit `fase 8 (<sigla>): resto de casos de uso`.

# Cómo darle GearTrace a Claude Code (guía rápida)

## Qué hay en este paquete
- `CLAUDE.md`: el contexto fijo (reglas, stack, carpetas, nombres). Claude Code lo lee solo en cada sesión.
- `docs/`: referencias que Claude Code consulta cuando la fase lo pide (catálogo exacto de clases sacado del draw.io, secuencias, casos de uso de la ERS, interfaces, pantallas, estilo, inconsistencias).
- `fases/`: 8 prompts, uno por fase, en orden. Cada uno dice qué leer, qué hacer, qué no hacer y cuándo está listo.

## 1. Preparar (una sola vez)
1. Instala Git y Python 3.13 en tu computador.
2. Instala Claude Code. En macOS o Linux: `curl -fsSL https://claude.ai/install.sh | bash`. En Windows (PowerShell): `irm https://claude.ai/install.ps1 | iex`. También sirve la app de escritorio de Claude, pestaña Code.
3. Crea una carpeta vacía `geartrace` y copia dentro **todo** este paquete: `CLAUDE.md` en la raíz, y las carpetas `docs/` y `fases/` al lado.
4. Exporta las pantallas de Penpot a `docs/pantallas/` (botón Exportar de cada marco, PNG). Los nombres están en `docs/pantallas/LEEME.md`. Hazlo antes de la fase 4.
5. En esa carpeta: `git init`, `git add .`, `git commit -m "paquete de contexto"`. Si quieren trabajar los cuatro, súbanlo a un repositorio privado de GitHub.
6. Abre una terminal en la carpeta y escribe `claude`. La primera vez te pide iniciar sesión: elige tu cuenta de Claude (la misma de este chat).

## 1b. Si ya hiciste fases con el despliegue anterior (SQLite en la Raspberry)
Lo hecho sirve. Copia a tu repositorio el `CLAUDE.md`, `docs/interfaces-y-despliegue.md`, `docs/pendientes-iniciales.md` y la carpeta `fases/` nuevos, y corre `fases/fase-2b-migrar-a-supabase.md` (pide crear antes dos proyectos gratis en Supabase). Después sigue con la fase 3 como siempre.

## 2. Correr cada fase
1. Abre `fases/fase-1-estructura-y-entorno.md`, copia lo que está debajo de la línea `---` y pégalo en Claude Code.
2. Claude Code te mostrará un plan. Léelo y respóndele "dale" o corrígelo.
3. Cuando termine, revisa el criterio de "Listo cuando" de la fase. Si algo falla, díselo en la misma sesión.
4. Revisa `PENDIENTES.md`: ahí anota lo que no estaba en el diseño. Lo que tenga ❗ decídanlo en grupo.
5. Al cerrar la fase, escribe `/clear` antes de pegar la siguiente. Así cada fase empieza limpia y gasta menos.
6. Repite con las fases 2, 2b y 3 a 7, en orden. La fase 8 es opcional: implementa el resto de casos de uso del diagrama, un módulo por vez.

Consejos
- No pegues dos fases juntas. Si una fase se hace larga, pídele que la termine en partes ("haz solo los puntos 1 a 3").
- Para ahorrar uso, puedes trabajar con Sonnet (`/model`) y dejar Opus para fases difíciles (3 y 5).
- Si cambian un diagrama, vuelvan a generar `docs/clases.json` (pídemelo aquí) y pídanle a Claude Code: "el catálogo cambió, actualiza el código para que pase test_nombres_diagrama".
- Lo que necesita tus cuentas (Supabase, Railway, Vercel, ngrok, GitHub, Amazon Developer) y la Raspberry real lo haces tú siguiendo lo que deja la fase 7.

## 3. ¿Los tokens son los mismos que los de este chat?
Sí, si entras a Claude Code con tu cuenta de Claude (plan Pro o Max): el uso de claude.ai y el de Claude Code salen del mismo límite compartido, que se renueva cada cierto tiempo. No hay un saldo aparte. Solo sería distinto si inicias sesión con una clave de API de la Console de Anthropic: eso se cobra aparte, por uso. Con `/status` dentro de Claude Code ves con qué cuenta estás.

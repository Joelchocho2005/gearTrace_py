# Fase 7 · Despliegue (Raspberry Pi, ngrok, Vercel)

---

Fase 7 de GearTrace: despliegue. Lee `CLAUDE.md` y `docs/interfaces-y-despliegue.md` (sección systemd). Muéstrame un plan corto antes de programar. No ejecutes nada contra cuentas reales: genera archivos e instrucciones; yo ejecuto los pasos con cuentas.

Objetivo: que la Raspberry Pi arranque todo sola y quede accesible por el dominio fijo de ngrok, y que el front quede publicado en Vercel.

Tareas
1. En `raspberry/`: `geartrace-api.service`, `geartrace-led.service` (root), `geartrace-ngrok.service`, `geartrace-ngrok-vigia.service` + `.timer` (cada minuto), `geartrace-respaldo.service` + `.timer` (diario, `sqlite3 .backup`, conserva 7 días), todos con `Restart=always` donde aplique y `EnvironmentFile` apuntando al `.env`.
2. Scripts: `instalar.sh` (paquetes del sistema, usuario `geartrace`, entornos virtuales, requirements, copia y habilita servicios, idempotente), `iniciar_bd.sh` (ya existe; revisarlo), `iniciar_ngrok.sh` (espera red y `/salud` de la API, luego `ngrok http --url=$NGROK_DOMINIO 8000` con `ngrok.yml`), `vigilar_ngrok.sh` (si el túnel no responde, reinicia `geartrace-ngrok.service`). Plantillas `ngrok.yml.ejemplo` y `.env.ejemplo`. Regla del grupo: ngrok nunca se inicia a mano.
3. Cabeceras: la API acepta solo el origen de Vercel (CORS) y la ruta `/alexa`; `ngrok-skip-browser-warning` si hace falta para las llamadas del front.
4. Vercel: verifica `vercel.json`, variables (`API_URL`, `JWT_SECRETO` compartido si el front valida el token), y escribe los pasos en `raspberry/DESPLIEGUE.md` (crear proyecto, raíz `geartrace_web`, variables, desplegar).
5. Recuperación: `raspberry/restaurar_respaldo.sh` y procedimiento probado en local (RNF-STO-01: ≤ 1 h).
6. `informes/datos-para-DCE.md`: tabla con todo lo que pide el documento de configuración del entorno: software y versiones exactas instaladas (`pip freeze`), librerías, variables de entorno (sin valores secretos), cuentas necesarias (ngrok, Vercel, Amazon Developer), ids que hay que anotar (dominio ngrok, skill id), cableado de la tira (GPIO 18, 5 V, GND, resistencia en la línea de datos) y requisitos previos.
7. Lista de verificación final para el laboratorio de HCI en `raspberry/VERIFICACION.md`: buscar un artículo desde el celular por Vercel y ver la luz en ≤ 2 s; pedirlo por voz; reiniciar la Raspberry y comprobar que todo vuelve solo.

Listo cuando
- `systemd-analyze verify raspberry/*.service` no da errores (o explícame por qué no se puede correr aquí).
- `shellcheck raspberry/*.sh` sin errores.
- Existen `DESPLIEGUE.md`, `VERIFICACION.md` y `informes/datos-para-DCE.md`.

Al terminar: los pasos que debo hacer yo con mis cuentas y commit `fase 7: despliegue en Raspberry Pi, ngrok y Vercel`.

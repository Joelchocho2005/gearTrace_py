# Fase 7 · Despliegue (Railway, Supabase, Vercel, escritorio y Raspberry Pi mínima)

---

Fase 7 de GearTrace: despliegue. Lee `CLAUDE.md` (secciones 3, 4 y 5) y `docs/interfaces-y-despliegue.md`. Muéstrame un plan corto antes de programar. No ejecutes nada contra cuentas reales: genera archivos e instrucciones; yo ejecuto los pasos con mis cuentas. Verifica en la documentación actual de cada servicio los nombres de opciones y límites del plan gratis antes de escribir los pasos.

Objetivo: API en Railway contra Supabase, web y PWA en Vercel, ejecutable de escritorio para el contador, y una Raspberry Pi que solo corre el servicio LED y el túnel, arranca sola y se recupera sola.

Tareas
1. **Railway (API)**: `geartrace_api/.python-version` (3.13), comando de inicio `uvicorn main:app --host 0.0.0.0 --port $PORT` y comando previo al despliegue `alembic upgrade head` (en `railway.json` o donde la documentación actual de Railway lo indique; sin Dockerfile). Variables: `DATABASE_URL`, `JWT_SECRETO`, `LED_URL` (dominio de ngrok), `LED_CLAVE`, `LED_TIEMPO_ESPERA_SEG`, `ALEXA_SKILL_ID`, `TARIFA_HORA_MANO_OBRA`, `ORIGENES_PERMITIDOS`. `GET /salud` para el chequeo de salud.
2. **Que la API no se duerma**: el plan gratis de Railway duerme el servicio sin tráfico y despertarlo rompería los 2 s del LED y los 3 s de la voz. Documenta un monitor gratuito (por ejemplo cron-job.org) que llame a `/salud` cada 5 minutos, y estima en `DESPLIEGUE.md` el consumo mensual frente a los $5 gratis.
3. **CORS**: la API acepta solo los orígenes de Vercel (web y PWA) y `http://127.0.0.1` (escritorio); `/alexa` no usa CORS.
4. **Vercel**: dos proyectos, `geartrace_web` (taller) y `geartrace_movil` (PWA), con `API_URL` = URL de Railway. Verifica `vercel.json` de ambos.
5. **Escritorio**: `herramientas/construir_escritorio.ps1` (Windows) que crea el entorno, instala dependencias y ejecuta PyInstaller con `geartrace_escritorio.spec`; `API_URL` se lee de un `config.ini` junto al ejecutable.
6. **Respaldo (RNF-STO-01)**: `.github/workflows/respaldo.yml`, diario, instala el cliente de PostgreSQL de la misma versión mayor que Supabase, corre `pg_dump` con el secreto `DATABASE_URL` y sube el archivo como artefacto con `retention-days: 7`. `herramientas/restaurar_respaldo.sh` con `pg_restore`/`psql` y procedimiento probado contra `geartrace-pruebas` (≤ 1 h).
7. **Raspberry Pi (solo lo básico)**: en `raspberry/` deja únicamente `geartrace-led.service` (root, `Restart=always`), `geartrace-ngrok.service`, `geartrace-ngrok-vigia.service` + `.timer` (cada minuto), `instalar.sh` (paquetes del sistema, entorno virtual solo con lo del servicio LED, copia y habilita servicios, idempotente), `iniciar_ngrok.sh` (espera red y `/salud` del servicio LED, luego `ngrok http --url=$NGROK_DOMINIO 8100` con `ngrok.yml`), `vigilar_ngrok.sh` (si el túnel no responde, reinicia `geartrace-ngrok.service`), `ngrok.yml.ejemplo` y `.env.ejemplo` (`LED_CLAVE`, `NGROK_DOMINIO`). Borra lo que ya no corre ahí (`geartrace-api.service`, `geartrace-respaldo.*`, `iniciar_bd.sh`). Regla del grupo: ngrok nunca se inicia a mano.
8. `DESPLIEGUE.md` en la raíz: pasos en orden para Supabase, Railway, Vercel (dos proyectos), monitor, GitHub Actions, escritorio, Raspberry y la skill de Alexa (endpoint `https://<app>.up.railway.app/alexa`).
9. `informes/datos-para-DCE.md`: software y versiones exactas por artefacto (`pip freeze`), librerías externas por artefacto (las de `CLAUDE.md` sección 3), variables de entorno (sin valores secretos), cuentas necesarias (Supabase, Railway, Vercel, ngrok, GitHub, Amazon Developer, cron-job.org), ids que hay que anotar (URL de Railway, dominio ngrok, skill id, proyectos de Supabase), cableado de la tira (GPIO 18, 5 V, GND, resistencia en la línea de datos) y requisitos previos.
10. `VERIFICACION.md`: buscar un artículo desde el celular del taller y ver la luz en ≤ 2 s; pedirlo por voz; abrir la PWA del cliente y la app del contador; reiniciar la Raspberry y comprobar que el LED y el túnel vuelven solos.

Listo cuando
- `systemd-analyze verify raspberry/*.service` no da errores (o explícame por qué no se puede correr aquí) y `shellcheck raspberry/*.sh herramientas/*.sh` sin errores.
- El flujo de respaldo pasa la validación de sintaxis (`actionlint` si está disponible).
- Existen `DESPLIEGUE.md`, `VERIFICACION.md` e `informes/datos-para-DCE.md`.

Al terminar: los pasos que debo hacer yo con mis cuentas y commit `fase 7: despliegue en Railway, Supabase, Vercel, escritorio y Raspberry Pi`.

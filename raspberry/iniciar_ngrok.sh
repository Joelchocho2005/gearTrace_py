#!/usr/bin/env bash
# Abre el túnel HTTPS de dominio fijo https://$NGROK_DOMINIO → servicio LED (127.0.0.1:8100).
# Lo ejecuta geartrace-ngrok.service (nunca a mano). Espera a que el servicio LED responda antes de abrirlo.
set -euo pipefail
CARPETA=/opt/geartrace_led
set -a; source "$CARPETA/.env"; set +a

DOMINIO="${NGROK_DOMINIO#https://}"; DOMINIO="${DOMINIO%/}"
[[ -n "$DOMINIO" ]] || { echo "Falta NGROK_DOMINIO en $CARPETA/.env"; exit 1; }
PUERTO="${LED_PUERTO:-8100}"

for _ in $(seq 1 30); do
    curl -fsS "http://127.0.0.1:$PUERTO/salud" >/dev/null 2>&1 && break
    sleep 2
done

exec ngrok http "127.0.0.1:$PUERTO" --url="https://$DOMINIO" \
    --config "$CARPETA/ngrok.yml" --log=stdout --log-level=warn

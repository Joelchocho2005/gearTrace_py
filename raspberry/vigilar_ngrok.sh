#!/usr/bin/env bash
# Vigía del túnel (geartrace-ngrok-vigia.timer, cada 2 min): si https://$NGROK_DOMINIO/salud no responde,
# reinicia primero el túnel y, si el servicio LED local tampoco responde, el servicio LED.
set -uo pipefail
CARPETA=/opt/geartrace_led
set -a; source "$CARPETA/.env"; set +a
DOMINIO="${NGROK_DOMINIO#https://}"; DOMINIO="${DOMINIO%/}"
PUERTO="${LED_PUERTO:-8100}"

if ! curl -fsS --max-time 5 "http://127.0.0.1:$PUERTO/salud" >/dev/null; then
    echo "Servicio LED sin respuesta: reiniciando geartrace-led"
    systemctl restart geartrace-led.service
    sleep 5
fi
if ! curl -fsS --max-time 10 -H "ngrok-skip-browser-warning: 1" "https://$DOMINIO/salud" >/dev/null; then
    echo "Túnel https://$DOMINIO sin respuesta: reiniciando geartrace-ngrok"
    systemctl restart geartrace-ngrok.service
fi

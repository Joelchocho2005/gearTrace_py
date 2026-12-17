#!/usr/bin/env bash
# Instala en la Raspberry Pi 4 (Raspberry Pi OS 64 bits) el servicio LED, el túnel de ngrok y su vigía.
# Idempotente: se puede volver a ejecutar para actualizar geartrace_led.py o los servicios.
#
# Uso, desde la carpeta del repositorio copiada o clonada en la Raspberry:
#   sudo NGROK_AUTHTOKEN=<token> NGROK_DOMINIO=<dominio>.ngrok-free.app raspberry/instalar.sh
# NGROK_AUTHTOKEN y NGROK_DOMINIO solo hacen falta la primera vez (quedan en /opt/geartrace_led).
# PYTHON=/ruta/a/python3.13 elige otro intérprete (por defecto python3.13 o python3 si ya es 3.13).
#
# Modo local (demostración sin Railway, DESPLIEGUE.md sección 8.7): sin ngrok, el servicio LED escucha en la
# red local (0.0.0.0:8100) y la API del PC lo llama directo. No pide authtoken ni dominio:
#   sudo MODO_LOCAL=1 raspberry/instalar.sh
# Para volver a producción basta correrlo otra vez sin MODO_LOCAL (con NGROK_* si nunca se pusieron).
set -euo pipefail
[[ $EUID -eq 0 ]] || { echo "Ejecútelo con sudo: sudo raspberry/instalar.sh"; exit 1; }

MODO_LOCAL="${MODO_LOCAL:-0}"
RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DESTINO=/opt/geartrace_led
CONFIG_ARRANQUE=/boot/firmware/config.txt

echo "1/7 Paquetes del sistema..."
apt-get update -qq
apt-get install -y -qq python3-venv python3-dev build-essential curl ca-certificates gnupg >/dev/null

echo "2/7 Python 3.13..."
if [[ -z "${PYTHON:-}" ]]; then
    if command -v python3.13 >/dev/null; then PYTHON="$(command -v python3.13)"; else PYTHON="$(command -v python3)"; fi
fi
VERSION="$("$PYTHON" -c 'import sys; print(f"{sys.version_info[0]}.{sys.version_info[1]}")')"
if [[ "$VERSION" != "3.13" ]]; then
    echo "ERROR: $PYTHON es Python $VERSION y GearTrace usa 3.13."
    echo "  Opción A (recomendada): grabar Raspberry Pi OS 64 bits basado en Debian 13 «Trixie» (trae 3.13)."
    echo "  Opción B: instalar uv y Python 3.13, y repetir con PYTHON:"
    echo "    curl -LsSf https://astral.sh/uv/install.sh | sh && ~/.local/bin/uv python install 3.13"
    echo "    sudo PYTHON=\$(~/.local/bin/uv python find 3.13) raspberry/instalar.sh"
    exit 1
fi
echo "    $PYTHON (Python $VERSION)"

echo "3/7 Audio analógico apagado (comparte el PWM con el GPIO 18 de la tira)..."
if [[ -f "$CONFIG_ARRANQUE" ]]; then
    if grep -qE '^dtparam=audio=on' "$CONFIG_ARRANQUE"; then
        cp "$CONFIG_ARRANQUE" "$CONFIG_ARRANQUE.antes-geartrace"
        sed -i 's/^dtparam=audio=on/dtparam=audio=off/' "$CONFIG_ARRANQUE"
        echo "    Cambiado a dtparam=audio=off (copia en $CONFIG_ARRANQUE.antes-geartrace). REINICIE al terminar."
    elif ! grep -qE '^dtparam=audio=off' "$CONFIG_ARRANQUE"; then
        echo "dtparam=audio=off" >> "$CONFIG_ARRANQUE"
        echo "    Agregado dtparam=audio=off. REINICIE al terminar."
    else
        echo "    Ya estaba apagado."
    fi
fi

echo "4/7 geartrace_led.py, scripts y entorno virtual en $DESTINO ..."
mkdir -p "$DESTINO"
cp "$RAIZ/geartrace_led/geartrace_led.py" "$RAIZ/geartrace_led/requirements.txt" \
   "$RAIZ/raspberry/iniciar_ngrok.sh" "$RAIZ/raspberry/vigilar_ngrok.sh" "$DESTINO/"
chmod 755 "$DESTINO/iniciar_ngrok.sh" "$DESTINO/vigilar_ngrok.sh"
if [[ -x "$DESTINO/.venv/bin/python" ]] && ! "$DESTINO/.venv/bin/python" -c 'import sys; assert sys.version_info[:2] == (3, 13)' 2>/dev/null; then
    rm -rf "$DESTINO/.venv"   # entorno de otra versión de Python: se rehace
fi
[[ -x "$DESTINO/.venv/bin/python" ]] || "$PYTHON" -m venv "$DESTINO/.venv"
"$DESTINO/.venv/bin/pip" install --quiet --upgrade pip
"$DESTINO/.venv/bin/pip" install --quiet -r "$DESTINO/requirements.txt"

echo "5/7 Configuración ($DESTINO/.env)..."
[[ -f "$DESTINO/.env" ]] || cp "$RAIZ/raspberry/.env.ejemplo" "$DESTINO/.env"
if ! grep -qE '^LED_CLAVE=.+' "$DESTINO/.env"; then
    CLAVE="$("$PYTHON" -c 'import secrets; print(secrets.token_urlsafe(32))')"
    sed -i "s|^LED_CLAVE=.*|LED_CLAVE=$CLAVE|" "$DESTINO/.env"
fi
if [[ -n "${NGROK_DOMINIO:-}" ]]; then
    DOMINIO="${NGROK_DOMINIO#https://}"; DOMINIO="${DOMINIO%/}"
    if grep -q '^NGROK_DOMINIO=' "$DESTINO/.env"; then
        sed -i "s|^NGROK_DOMINIO=.*|NGROK_DOMINIO=$DOMINIO|" "$DESTINO/.env"
    else
        echo "NGROK_DOMINIO=$DOMINIO" >> "$DESTINO/.env"
    fi
fi
if [[ "$MODO_LOCAL" == "1" ]]; then
    sed -i 's|^LED_HOST=.*|LED_HOST=0.0.0.0|' "$DESTINO/.env"     # la API del PC llega por la red local
else
    sed -i 's|^LED_HOST=.*|LED_HOST=127.0.0.1|' "$DESTINO/.env"   # producción: solo por el túnel de ngrok
fi
chmod 600 "$DESTINO/.env"

if [[ "$MODO_LOCAL" == "1" ]]; then
    echo "6/7 Modo local: sin ngrok (se detiene el túnel si estaba instalado)..."
    systemctl disable --now geartrace-ngrok-vigia.timer geartrace-ngrok.service >/dev/null 2>&1 || true
    echo "7/7 Servicio LED en systemd (arranca solo al encender)..."
    cp "$RAIZ"/raspberry/geartrace-led.service /etc/systemd/system/
    systemctl daemon-reload
    systemctl enable geartrace-led.service >/dev/null
    systemctl restart geartrace-led.service
    sleep 3
    IP="$(hostname -I | awk '{print $1}')"
    echo
    echo "Listo (modo local). Variables para el .env del PC:"
    echo "  LED_URL=http://$IP:8100"
    echo "  $(grep '^LED_CLAVE=' "$DESTINO/.env")"
    echo "Prueba desde el PC: curl http://$IP:8100/salud"
    echo "Registros: journalctl -u geartrace-led -f"
    exit 0
fi
grep -qE '^NGROK_DOMINIO=.+' "$DESTINO/.env" || { echo "ERROR: falta NGROK_DOMINIO (vea el uso al inicio)."; exit 1; }

echo "6/7 Agente ngrok..."
if ! command -v ngrok >/dev/null; then
    curl -fsSL https://ngrok-agent.s3.amazonaws.com/ngrok.asc -o /etc/apt/trusted.gpg.d/ngrok.asc
    echo "deb https://ngrok-agent.s3.amazonaws.com bookworm main" > /etc/apt/sources.list.d/ngrok.list
    apt-get update -qq && apt-get install -y -qq ngrok >/dev/null
fi
if [[ -n "${NGROK_AUTHTOKEN:-}" ]]; then
    ngrok config add-authtoken "$NGROK_AUTHTOKEN" --config "$DESTINO/ngrok.yml" >/dev/null
fi
[[ -f "$DESTINO/ngrok.yml" ]] || { echo "ERROR: falta el authtoken de ngrok (NGROK_AUTHTOKEN=...)."; exit 1; }
chmod 600 "$DESTINO/ngrok.yml"

echo "7/7 Servicios systemd (arrancan solos al encender)..."
cp "$RAIZ"/raspberry/geartrace-led.service "$RAIZ"/raspberry/geartrace-ngrok.service \
   "$RAIZ"/raspberry/geartrace-ngrok-vigia.service "$RAIZ"/raspberry/geartrace-ngrok-vigia.timer /etc/systemd/system/
systemctl daemon-reload
systemctl enable geartrace-led.service geartrace-ngrok.service geartrace-ngrok-vigia.timer >/dev/null
systemctl restart geartrace-led.service
sleep 3
systemctl restart geartrace-ngrok.service
systemctl start geartrace-ngrok-vigia.timer
sleep 5

DOMINIO="$(grep '^NGROK_DOMINIO=' "$DESTINO/.env" | cut -d= -f2-)"
echo
echo "Listo. Variables para Railway (servicio de la API):"
echo "  LED_URL=https://$DOMINIO"
echo "  $(grep '^LED_CLAVE=' "$DESTINO/.env")"
echo "Pruebas:"
echo "  curl http://127.0.0.1:8100/salud                                          (local)"
echo "  curl -H 'ngrok-skip-browser-warning: 1' https://$DOMINIO/salud            (desde cualquier equipo)"
echo "Registros: journalctl -u geartrace-led -f    journalctl -u geartrace-ngrok -f"

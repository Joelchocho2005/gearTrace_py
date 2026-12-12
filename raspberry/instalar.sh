#!/usr/bin/env bash
# Instala el servicio LED en la Raspberry Pi (Raspberry Pi OS). Idempotente.
# Uso, desde la carpeta del repositorio copiada a la Raspberry:  sudo raspberry/instalar.sh
set -euo pipefail
[[ $EUID -eq 0 ]] || { echo "Ejecútelo con sudo: sudo raspberry/instalar.sh"; exit 1; }

RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DESTINO=/opt/geartrace_led

echo "1/5 Paquetes del sistema (python3-venv)..."
apt-get install -y python3-venv python3-dev >/dev/null

echo "2/5 Copiando geartrace_led.py a $DESTINO ..."
mkdir -p "$DESTINO"
cp "$RAIZ/geartrace_led/geartrace_led.py" "$RAIZ/geartrace_led/requirements.txt" "$DESTINO/"

echo "3/5 Entorno virtual y dependencias (FastAPI, Uvicorn, rpi_ws281x)..."
[[ -x "$DESTINO/.venv/bin/python" ]] || python3 -m venv "$DESTINO/.venv"
"$DESTINO/.venv/bin/pip" install --quiet -r "$DESTINO/requirements.txt"

echo "4/5 Configuración ($DESTINO/.env)..."
if [[ ! -f "$DESTINO/.env" ]]; then
    cp "$RAIZ/raspberry/.env.ejemplo" "$DESTINO/.env"
fi
if ! grep -qE '^LED_CLAVE=.+' "$DESTINO/.env"; then
    CLAVE="$(python3 -c 'import secrets; print(secrets.token_urlsafe(24))')"
    sed -i "s|^LED_CLAVE=.*|LED_CLAVE=$CLAVE|" "$DESTINO/.env"
fi
chmod 600 "$DESTINO/.env"

echo "5/5 Servicio systemd (arranca solo al encender la Raspberry)..."
cp "$RAIZ/raspberry/geartrace-led.service" /etc/systemd/system/
systemctl daemon-reload
systemctl enable --now geartrace-led.service
systemctl restart geartrace-led.service
sleep 2

IP="$(hostname -I | awk '{print $1}')"
echo
echo "Listo. Ponga en el .env del PC:"
echo "  LED_URL=http://$IP:8100"
echo "  $(grep '^LED_CLAVE=' "$DESTINO/.env")"
echo "Prueba: curl http://$IP:8100/salud   →  {\"estado\":\"ok\",\"simulado\":false}"
echo "Registro: journalctl -u geartrace-led -f"

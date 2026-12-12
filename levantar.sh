#!/usr/bin/env bash
# Levanta GearTrace en desarrollo (Linux/macOS): PostgreSQL local, migraciones, datos de demostración,
# API :8000, front :3000 y LED simulado :8100. Ctrl+C detiene todo.
# Opciones: --sin-bd --sin-demo --sin-navegador --instalar   (ver herramientas/levantar_desarrollo.py)
set -euo pipefail
RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [[ -x "$RAIZ/.venv/bin/python" ]]; then
    PYTHON="$RAIZ/.venv/bin/python"
elif command -v python3.13 >/dev/null; then
    PYTHON="$(command -v python3.13)"
else
    PYTHON="$(command -v python3)"
fi
exec "$PYTHON" "$RAIZ/herramientas/levantar_desarrollo.py" "$@"

#!/usr/bin/env bash
# Crea o actualiza la base PostgreSQL de DATABASE_URL (esquemas seg, cli, inv, ser, aba, fin)
# con las migraciones de Alembic y carga los datos de demostración.
# Idempotente: se puede ejecutar varias veces.
# En desarrollo, antes: herramientas/pg_local.sh iniciar  (PostgreSQL local en lugar de Supabase)
# Uso: herramientas/iniciar_bd.sh   (PYTHON=/ruta/al/python para usar otro intérprete)
set -euo pipefail

RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PYTHON="${PYTHON:-$RAIZ/.venv/bin/python}"
if [[ ! -x "$PYTHON" ]]; then
    PYTHON="$(command -v python3)"
fi

cd "$RAIZ/geartrace_api"
echo "Aplicando migraciones..."
"$PYTHON" -m alembic upgrade head
echo "Cargando datos de demostración..."
"$PYTHON" datos_demo.py

#!/usr/bin/env bash
# Comando único de pruebas (fase 6): levanta lo necesario, corre todo y regenera los informes.
#
#   1. PostgreSQL local (herramientas/pg_local.sh) si DATABASE_URL_PRUEBAS apunta a 127.0.0.1 y está apagado.
#   2. pytest completo con cobertura: Modelo, API, LED, Alexa, GUI (Playwright), nombres, dependencias y RNF.
#      → informes/nombres.md, informes/cobertura.txt, informes/datos/*.json
#   3. RNF-PER-04: API (uvicorn, proceso aparte) + servicio LED simulado sobre la base de DATABASE_URL_PRUEBAS
#      con datos de demostración, y 20 usuarios con herramientas/carga_rnf_per_04.py.
#   4. informes/rnf.md y informes/matriz-trazabilidad.md.
#   5. Detiene lo que levantó (también con Ctrl+C).
#
# Uso: herramientas/pruebas.sh [--minutos N] [--sin-carga] [-- argumentos extra para pytest]
#   --minutos N   duración de RNF-PER-04 (por defecto 1; el requisito completo es 10)
#   --sin-carga   omite el paso 3
set -uo pipefail

RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PYTHON="${PYTHON:-$RAIZ/.venv/bin/python}"
[[ -x "$PYTHON" ]] || PYTHON="$(command -v python3)"
MINUTOS=1
CARGA=1
EXTRA=()
while [[ $# -gt 0 ]]; do
    case "$1" in
        --minutos) MINUTOS="$2"; shift 2 ;;
        --sin-carga) CARGA=0; shift ;;
        --) shift; EXTRA=("$@"); break ;;
        *) EXTRA+=("$1"); shift ;;
    esac
done

cd "$RAIZ"
mkdir -p informes/datos
PG_LEVANTADO=0
PIDS=()
TEMPORAL="$(mktemp -d)"

limpiar() {
    for pid in "${PIDS[@]}"; do kill "$pid" 2>/dev/null; wait "$pid" 2>/dev/null; done
    [[ $PG_LEVANTADO -eq 1 ]] && herramientas/pg_local.sh detener >/dev/null 2>&1 && echo "PostgreSQL local detenido."
    rm -rf "$TEMPORAL"
}
trap limpiar EXIT
trap 'exit 130' INT TERM

paso() { printf '\n\033[1m== %s\033[0m\n' "$*"; }
puerto_libre() { "$PYTHON" -c 'import socket; s=socket.socket(); s.bind(("127.0.0.1",0)); print(s.getsockname()[1])'; }
esperar_salud() {
    for _ in $(seq 1 100); do
        "$PYTHON" -c "import httpx,sys; sys.exit(httpx.get('$1/salud', timeout=1).status_code != 200)" 2>/dev/null && return 0
        sleep 0.2
    done
    return 1
}

URL_PRUEBAS="$(cd geartrace_api && "$PYTHON" -c 'from geartrace.nucleo_comun import configuracion as c; print(c.url_bd_pruebas() or "")')"

paso "1. Base de datos de pruebas"
if [[ -z "$URL_PRUEBAS" ]]; then
    echo "DATABASE_URL_PRUEBAS no está definida: se saltan las pruebas de PostgreSQL y RNF-PER-04."
    CARGA=0
elif [[ "$URL_PRUEBAS" == *"@127.0.0.1:"* || "$URL_PRUEBAS" == *"@localhost:"* ]]; then
    if herramientas/pg_local.sh estado >/dev/null 2>&1; then
        echo "PostgreSQL local ya estaba en marcha."
    else
        herramientas/pg_local.sh iniciar >/dev/null && PG_LEVANTADO=1 && echo "PostgreSQL local iniciado."
    fi
else
    echo "Se usa la base de pruebas remota de DATABASE_URL_PRUEBAS."
fi

paso "2. pytest completo con cobertura"
"$PYTHON" -m pytest -q --cov=geartrace_api/geartrace --cov=geartrace_web --cov=geartrace_led \
    --cov-report=term:skip-covered "${EXTRA[@]}" | tee "$TEMPORAL/pytest.txt"
RESULTADO_PYTEST=${PIPESTATUS[0]}
{
    echo "Cobertura de líneas (pytest --cov), generada por herramientas/pruebas.sh el $(date '+%d/%m/%Y %H:%M')."
    echo "Solo se listan los archivos con líneas sin cubrir; la mayoría son operaciones que aún lanzan NotImplementedError."
    echo
    sed -n '/^Name /,/^TOTAL/p' "$TEMPORAL/pytest.txt"
} > informes/cobertura.txt

RESULTADO_CARGA=0
if [[ $CARGA -eq 1 ]]; then
    paso "3. RNF-PER-04: 20 usuarios durante $MINUTOS min (API y LED en procesos aparte, PostgreSQL)"
    (cd geartrace_api && DATABASE_URL="$URL_PRUEBAS" "$PYTHON" -m alembic upgrade head >/dev/null \
        && DATABASE_URL="$URL_PRUEBAS" "$PYTHON" datos_demo.py >/dev/null) || { echo "No se pudo preparar la base"; exit 1; }
    P_LED="$(puerto_libre)"; P_API="$(puerto_libre)"
    CLAVE="$("$PYTHON" -c 'import secrets; print(secrets.token_hex(16))')"
    (cd geartrace_led && LED_SIMULADO=1 LED_CLAVE="$CLAVE" LED_BD="$TEMPORAL/led_local.db" \
        exec "$PYTHON" -m uvicorn geartrace_led:app --host 127.0.0.1 --port "$P_LED" --log-level warning) \
        > "$TEMPORAL/led.log" 2>&1 &
    PIDS+=($!)
    (cd geartrace_api && DATABASE_URL="$URL_PRUEBAS" LED_URL="http://127.0.0.1:$P_LED" LED_CLAVE="$CLAVE" \
        PLANIFICADOR_ACTIVO=0 exec "$PYTHON" -m uvicorn main:app --host 127.0.0.1 --port "$P_API" --log-level warning) \
        > "$TEMPORAL/api.log" 2>&1 &
    PIDS+=($!)
    if esperar_salud "http://127.0.0.1:$P_API" && esperar_salud "http://127.0.0.1:$P_LED"; then
        "$PYTHON" herramientas/carga_rnf_per_04.py --url "http://127.0.0.1:$P_API" --minutos "$MINUTOS"
        RESULTADO_CARGA=$?
    else
        echo "La API o el servicio LED no arrancaron."; RESULTADO_CARGA=1
    fi
fi

paso "4. Informes"
"$PYTHON" herramientas/informe_rnf.py
"$PYTHON" herramientas/matriz_trazabilidad.py

paso "Resumen"
grep -E "passed|failed|error" "$TEMPORAL/pytest.txt" | tail -1
grep -E "^TOTAL" informes/cobertura.txt | awk '{print "Cobertura total: " $NF}'
echo "Informes: informes/nombres.md, informes/rnf.md, informes/matriz-trazabilidad.md, informes/cobertura.txt"
[[ $RESULTADO_PYTEST -eq 0 && $RESULTADO_CARGA -eq 0 ]]

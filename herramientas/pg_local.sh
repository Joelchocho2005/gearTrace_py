#!/usr/bin/env bash
# PostgreSQL local de desarrollo (sustituye a Supabase en el PC), sin sudo ni Docker.
# Crea un clúster propio del usuario, fuera del repositorio, que escucha solo en
# 127.0.0.1 y en un puerto no estándar para no chocar con otros PostgreSQL del equipo.
#
# Uso: herramientas/pg_local.sh iniciar | detener | estado | url
#
# Variables (opcionales):
#   PG_LOCAL_PUERTO  puerto del clúster (por defecto 5434)
#   PG_LOCAL_DATOS   carpeta del clúster (por defecto ~/.local/share/geartrace-pg)
#
# Al iniciar por primera vez crea el rol "geartrace" (contraseña "geartrace", solo local)
# y las bases "geartrace" y "geartrace_pruebas". Las URL para el .env se ven con: url
set -euo pipefail

PUERTO="${PG_LOCAL_PUERTO:-5434}"
DATOS="${PG_LOCAL_DATOS:-$HOME/.local/share/geartrace-pg}"
REGISTRO="$DATOS/postgres.log"
USUARIO_BD="geartrace"
CLAVE_BD="geartrace"

inicializar() {
    [[ -f "$DATOS/PG_VERSION" ]] && return
    echo "Creando el clúster en $DATOS ..."
    mkdir -p "$DATOS"
    local archivo_clave
    archivo_clave="$(mktemp)"
    echo "$CLAVE_BD" > "$archivo_clave"
    initdb -D "$DATOS" -U "$USUARIO_BD" --pwfile="$archivo_clave" \
        --auth-local=scram-sha-256 --auth-host=scram-sha-256 -E UTF8 --locale=C.UTF-8 >/dev/null
    rm -f "$archivo_clave"
}

arrancar() {
    if pg_ctl -D "$DATOS" status >/dev/null 2>&1; then
        echo "El clúster ya está en marcha (puerto $(puerto_activo))."
        return
    fi
    pg_ctl -D "$DATOS" -l "$REGISTRO" -w \
        -o "-p $PUERTO -c listen_addresses=127.0.0.1 -k $DATOS" start >/dev/null
    echo "PostgreSQL local en 127.0.0.1:$PUERTO"
}

puerto_activo() {
    sed -n '4p' "$DATOS/postmaster.pid" 2>/dev/null || echo "$PUERTO"
}

crear_bases() {
    local p
    p="$(puerto_activo)"
    for base in geartrace geartrace_pruebas; do
        if ! PGPASSWORD="$CLAVE_BD" psql -h 127.0.0.1 -p "$p" -U "$USUARIO_BD" -d postgres -tAc \
            "SELECT 1 FROM pg_database WHERE datname='$base'" | grep -q 1; then
            PGPASSWORD="$CLAVE_BD" createdb -h 127.0.0.1 -p "$p" -U "$USUARIO_BD" "$base"
            echo "Base creada: $base"
        fi
    done
}

mostrar_url() {
    local p
    p="$(puerto_activo)"
    echo "DATABASE_URL=postgresql+psycopg://$USUARIO_BD:$CLAVE_BD@127.0.0.1:$p/geartrace"
    echo "DATABASE_URL_PRUEBAS=postgresql+psycopg://$USUARIO_BD:$CLAVE_BD@127.0.0.1:$p/geartrace_pruebas"
}

case "${1:-}" in
    iniciar) inicializar; arrancar; crear_bases; mostrar_url ;;
    detener) pg_ctl -D "$DATOS" -m fast stop ;;
    estado)  pg_ctl -D "$DATOS" status ;;
    url)     mostrar_url ;;
    *) echo "Uso: $0 iniciar | detener | estado | url" >&2; exit 2 ;;
esac

#!/usr/bin/env bashio
# shellcheck shell=bash
set -e

# Read HA addon options
LOGGING_LEVEL="$(bashio::config 'logging_level')"
export LOGGING_LEVEL

# /data survives updates; /config is the add-on config folder (aliases.yaml).
export LIVE_TV_DATA_DIR="/data"
export LIVE_TV_CONFIG_DIR="/config"
export HOST="0.0.0.0"
export PORT="7000"

# Admin page: served through Home Assistant ingress (Supervisor proxy at 172.30.32.2).
export ADMIN_HOST="0.0.0.0"
export ADMIN_PORT="8099"
export ADMIN_ALLOWED_IPS="172.30.32.2"
export ADMIN_PREFIX_HEADER="X-Ingress-Path"

# Optional values are exported only when set, so the app's own defaults stay in charge.
export_opt() { # <option> <ENV_NAME>
    if bashio::config.has_value "$1"; then
        export "$2=$(bashio::config "$1")"
    fi
}
export_opt admin_url ADMIN_URL
export_opt access_token LIVE_TV_ACCESS_TOKEN
export_opt source_nuvio_live_sports_manifest_url SOURCE_NUVIO_LIVE_SPORTS_MANIFEST_URL
export_opt source_cnc_manifest_url SOURCE_CNC_MANIFEST_URL
export_opt source_pengu_manifest_url SOURCE_PENGU_MANIFEST_URL
export_opt source_sports_streams_manifest_url SOURCE_SPORTS_STREAMS_MANIFEST_URL

bashio::log.info "Starting Live TV: Stremio routes on ${PORT}, admin page on ${ADMIN_PORT} (ingress)..."
exec live-tv

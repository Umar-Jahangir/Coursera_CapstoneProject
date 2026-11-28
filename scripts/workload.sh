#!/usr/bin/env bash
set -euo pipefail
accountops_url="${ACCOUNTOPS_URL:-http://127.0.0.1:8080}"
for round in $(seq 1 75); do
  curl -fsS "${accountops_url}/api/accounts?limit=3" >/dev/null
  curl -fsS "${accountops_url}/api/accounts/search?q=demo" >/dev/null
  sleep 1
done
curl -fsS "${accountops_url}/api/telemetry"
printf '\n'

#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
if [[ -e .env ]]; then
  echo ".env already exists"
  exit 0
fi
umask 077
python3 - <<'PY' > .env
from secrets import token_hex
for name in ("AUDIT_KEY", "POSTGRES_PASSWORD", "GRAFANA_PASSWORD"):
    print(name + "=" + token_hex(24))
PY
printf '%s\n' 'Created private .env'

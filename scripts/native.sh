#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p .runtime
accountops_python="${PYTHON:-.venv/bin/python}"
export AUDIT_KEY="${AUDIT_KEY:-$("$accountops_python" -c 'import secrets; print(secrets.token_urlsafe(32))')}"
export AUDIT_URL="${AUDIT_URL:-http://127.0.0.1:8081}"
"$accountops_python" -m uvicorn backend.audit:app_factory --factory --host 127.0.0.1 --port 8081 &
audit_pid=$!
"$accountops_python" -m uvicorn backend.account:app_factory --factory --host 127.0.0.1 --port 8080 &
account_pid=$!
trap 'kill "$audit_pid" "$account_pid" 2>/dev/null || true' EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
wait -n "$audit_pid" "$account_pid"

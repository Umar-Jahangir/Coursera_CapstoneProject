#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")/.."
python_bin="${PYTHON:-.venv/bin/python}"
mode="${1:---full}"
failed=0
blocked=0

stage() {
  local label="$1"
  shift
  printf '\n[%s]\n' "$label"
  if "$@"; then
    printf 'PASS %s\n' "$label"
  else
    printf 'FAIL %s\n' "$label"
    failed=1
  fi
}
unavailable() {
  printf 'BLOCKED %s — %s\n' "$1" "$2"
  blocked=1
}
scan() {
  local name="$1"
  shift
  if command -v "$name" >/dev/null; then
    stage "$name" "$name" "$@"
  else
    unavailable "$name" 'tool unavailable in the execution environment'
  fi
}
prepare() {
  if [[ -e .git ]]; then
    git rev-parse --short HEAD && git diff --check || return 1
  else
    printf '%s\n' 'Using source archive contents'
  fi
  test -r requirements.txt && test -r frontend/package.json
}
deps() {
  if [[ "$mode" == "--full" ]]; then
    "$python_bin" -m pip install -r requirements-dev.txt && npm --prefix frontend ci --no-audit --no-fund
  else
    "$python_bin" -c 'import fastapi, sqlalchemy, httpx, uvicorn, yaml' && node --version
  fi
}
stage 'Source preparation' prepare
stage 'Dependency preparation' deps
stage 'Formatting and syntax' "$python_bin" scripts/static_checks.py format
stage 'React and Tailwind build' npm --prefix frontend run build
stage 'Deployment configuration checks' "$python_bin" scripts/validate_config.py
if (( failed )); then exit 1; fi
stage 'Unit, integration and core coverage gate' "$python_bin" -m scripts.coverage_check
stage 'React DOM workflow against both services' env PYTHON="$python_bin" npm --prefix frontend run test:dom
stage 'Offline defensive source and control checks' "$python_bin" scripts/static_checks.py security
scan bandit -r backend -ll
scan pip-audit -r requirements-postgres.txt
if (( failed )); then exit 1; fi
if [[ "$mode" == "--diagnostic" ]]; then
  stage 'ASGI and independent Activity-process smoke' "$python_bin" -m scripts.smoke --asgi
fi
if docker info --format '{{.ServerVersion}}'; then
  stage 'Docker image build' docker build -t accountops:local .
  if (( failed )); then exit 1; fi
  scan trivy image --exit-code 1 --severity HIGH,CRITICAL accountops:local
  if (( failed || blocked )); then exit 1; fi
  stage 'Local compose environment' scripts/generate-env.sh
  stage 'Local deployment' docker compose up -d --wait
  if (( failed )); then exit 1; fi
  stage 'HTTP smoke tests' "$python_bin" -m scripts.smoke
  stage 'Browser end-to-end checks' npm --prefix frontend test
  stage 'Deployment verification' docker compose ps
else
  unavailable 'Build, Trivy, deployment and HTTP verification' 'Docker daemon inaccessible'
fi
if (( failed || blocked )); then
  printf '\nPipeline completed with failures or blocked stages.\n'
  exit 1
fi
printf '\nAll pipeline stages passed.\n'

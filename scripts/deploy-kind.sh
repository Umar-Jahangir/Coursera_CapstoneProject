#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
cluster="${ACCOUNTOPS_KIND_CLUSTER:-accountops}"
command -v kind
command -v kubectl
docker info --format '{{.ServerVersion}}'
if ! kind get clusters | grep -Fxq "$cluster"; then
  kind create cluster --name "$cluster"
fi
ctx="kind-$cluster"
docker build -t accountops:local .
kind load docker-image --name "$cluster" accountops:local
kubectl --context "$ctx" create namespace accountops --dry-run=client -o yaml | kubectl --context "$ctx" apply -f -
if ! kubectl --context "$ctx" -n accountops get secret accountops-audit >/dev/null 2>&1; then
  python3 -c 'from secrets import token_hex; print("AUDIT_KEY="+token_hex(24))' |
    kubectl --context "$ctx" -n accountops create secret generic accountops-audit --from-env-file=/dev/stdin
fi
kubectl --context "$ctx" apply --dry-run=server -f infrastructure/kubernetes.yaml
kubectl --context "$ctx" apply -f infrastructure/kubernetes.yaml
kubectl --context "$ctx" -n accountops rollout status deployment/accounts --timeout=120s
kubectl --context "$ctx" -n accountops rollout status deployment/audit --timeout=120s
kubectl --context "$ctx" -n accountops get pods,services,pvc

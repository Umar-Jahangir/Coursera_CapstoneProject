"""Perform an offline structural check of the packaged deployment definitions."""
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    "compose.yaml",
    "infrastructure/kubernetes.yaml",
    "infrastructure/tekton.yaml",
    "monitoring/prometheus.yml",
    "monitoring/provisioning/datasources/prometheus.yml",
    "monitoring/provisioning/dashboards/accountops.yml",
    ".github/workflows/accountops.yml",
)


def main():
    for name in FILES:
        docs = list(yaml.load_all((ROOT / name).read_text(), Loader=yaml.BaseLoader))
        assert docs and all(isinstance(doc, dict) for doc in docs)
        if name.endswith("kubernetes.yaml"):
            kinds = [doc["kind"] for doc in docs]
            assert all(kinds.count(kind) == 2 for kind in ("Deployment", "Service", "PersistentVolumeClaim"))
            assert kinds.count("ConfigMap") == 1
            for deployment in (doc for doc in docs if doc["kind"] == "Deployment"):
                container, = deployment["spec"]["template"]["spec"]["containers"]
                assert all(key in container for key in ("startupProbe", "readinessProbe", "livenessProbe", "resources"))
                assert {"requests", "limits"} <= container["resources"].keys()
                assert any("secretKeyRef" in entry.get("valueFrom", {}) for entry in container["env"])
                assert container["volumeMounts"]
        print(f"{name}: {len(docs)} YAML document(s) parsed")
    dashboard = json.loads((ROOT / "monitoring/dashboards/accountops.json").read_text())
    assert len(dashboard["panels"]) == 5
    print("Grafana dashboard: 5 panels in valid JSON")


if __name__ == "__main__":
    main()

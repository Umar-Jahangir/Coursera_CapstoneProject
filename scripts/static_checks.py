"""Offline source hygiene and scoped defensive checks."""
import ast
import re
import subprocess
import sys
import tokenize
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RULES = {"eval", "exec", "pickle.loads", "os.system", "subprocess.shell", "yaml.unsafe_load"}


def source_files():
    if (ROOT / ".git").exists():
        catalog = subprocess.check_output(["git", "ls-files"], cwd=ROOT, text=True).splitlines()
        return [ROOT / name for name in catalog if not name.startswith(".")]
    directories = ("backend", "frontend", "infrastructure", "monitoring", "scripts", "tests")
    sources = sorted(path for name in directories for path in (ROOT / name).rglob("*")
                     if path.is_file() and not {"node_modules", "dist", "__pycache__"}.intersection(path.parts))
    return sources + [ROOT / "compose.yaml"]


def main():
    mode = sys.argv[1]
    issues = []
    checked = 0
    for path in source_files():
        if path.suffix not in {".py", ".jsx", ".js", ".mjs", ".sh", ".yaml", ".yml", ".html", ".css"}:
            continue
        source = path.read_text()
        checked += 1
        relative = path.relative_to(ROOT)
        if mode == "format":
            for number, line in enumerate(source.splitlines(), 1):
                if line.rstrip() != line:
                    issues.append(f"{relative}:{number} trailing whitespace")
            if not source.endswith("\n"):
                issues.append(f"{relative} missing final newline")
        if path.suffix != ".py":
            continue
        with tokenize.open(path) as stream:
            tree = ast.parse(stream.read(), filename=str(relative))
        if mode != "security" or path.parent.name != "backend":
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                name = ast.unparse(node.func)
                if name in RULES or any(kw.arg == "shell" and isinstance(kw.value, ast.Constant)
                                        and kw.value.value is True for kw in node.keywords):
                    issues.append(f"{relative}:{node.lineno} unsafe execution primitive")
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                if re.search(r"-----BEGIN [A-Z ]*PRIVATE KEY-----|\b(?:ghp|github_pat)_[A-Za-z0-9_]{25,}", node.value):
                    issues.append(f"{relative}:{node.lineno} credential-like text")
    print(f"{mode}: {checked} source files examined; {len(issues)} findings")
    print("\n".join(issues))
    return bool(issues)


if __name__ == "__main__":
    sys.exit(main())

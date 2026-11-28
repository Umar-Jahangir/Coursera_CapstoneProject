"""Count executable Python lines using the standard library tracer."""
import json
import sys
import trace
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run():
    tests = unittest.defaultTestLoader.discover(str(ROOT / "tests"))
    return unittest.TextTestRunner(verbosity=2).run(tests).wasSuccessful()


def main():
    tracer = trace.Trace(count=True, trace=False, ignoredirs=[sys.base_prefix, sys.prefix])
    passed = tracer.runfunc(run)
    lines = tracer.results().counts
    files = ["account.py", "audit.py", "telemetry.py", "store.py"]
    report = {}
    for module in files:
        path = ROOT / "backend" / module
        executable = {line for line in trace._find_executable_linenos(str(path)) if line > 0}
        missed = sorted(line for line in executable if not lines.get((str(path), line)))
        coverage = 100 * (len(executable) - len(missed)) / len(executable)
        report[module] = {"executed": len(executable) - len(missed), "executable": len(executable),
                          "percent": round(coverage, 2), "missing_lines": missed}
        print(f"{module:<12} {report[module]['executed']:>3}/{len(executable):<3} {coverage:>6.2f}%  Missing: {missed}")
    runtime = ROOT / ".runtime"
    runtime.mkdir(exist_ok=True)
    (runtime / "coverage.json").write_text(json.dumps(report, indent=2))
    print("Metric: executable line coverage. Core threshold: 95%.")
    return 0 if passed and report["account.py"]["percent"] >= 95 else 1


if __name__ == "__main__":
    sys.exit(main())

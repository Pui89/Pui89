#!/usr/bin/env python3
"""Offline-first native test runner for the six PUI89 product repositories.

No cloning, dependency installation, cloud execution, or GitHub Actions is performed.
Place the six repositories as sibling directories under --root, or pass --repo NAME=PATH.
Only already-installed Python/pytest environments are used.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

PRODUCTS = {
    "AI HOME": "AI-Home-Safety-Robot",
    "AI NOMAD": "AI-Mobile-Assistant-Robot",
    "Sentinel": "PUI89-All-Terrain-Inspection-Robot",
    "Global SUV": "PUI89-AI-Global-SUV",
    "Step-Through Scooter": "AI-Step-Through-Scooter",
    "Coconut Harvest AI": "Coconut-Harvest-AI",
}


def run(cmd: list[str], cwd: Path, timeout: int) -> dict:
    try:
        p = subprocess.run(cmd, cwd=cwd, text=True, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, timeout=timeout, check=False)
        return {"returncode": p.returncode, "output": p.stdout}
    except subprocess.TimeoutExpired as exc:
        out = exc.stdout or ""
        if isinstance(out, bytes):
            out = out.decode("utf-8", "replace")
        return {"returncode": 124, "output": out + "\nTIMEOUT"}
    except OSError as exc:
        return {"returncode": 127, "output": f"EXECUTION_ERROR: {exc}"}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, default=Path.cwd(),
                    help="Directory containing the six checked-out product repositories.")
    ap.add_argument("--repo", action="append", default=[], metavar="PRODUCT=PATH",
                    help="Override/add a product path. Repeat as needed.")
    ap.add_argument("--timeout", type=int, default=1800,
                    help="Per-repository test timeout in seconds (default: 1800).")
    ap.add_argument("--output-dir", type=Path, default=Path("artifacts/pui89-native-tests"),
                    help="Where timestamped JSON and text logs are written.")
    ap.add_argument("--dry-run", action="store_true",
                    help="Discover repositories and commands without executing pytest.")
    args = ap.parse_args()

    root = args.root.resolve()
    paths = {label: root / dirname for label, dirname in PRODUCTS.items()}
    for entry in args.repo:
        if "=" not in entry:
            ap.error(f"Invalid --repo {entry!r}; expected PRODUCT=PATH")
        label, raw_path = entry.split("=", 1)
        paths[label] = Path(raw_path).resolve()

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    outdir = args.output_dir if args.output_dir.is_absolute() else root / args.output_dir
    outdir.mkdir(parents=True, exist_ok=True)
    report = {
        "schema": "pui89.native-test-run.v1",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "execution_policy": {
            "network": "not_used",
            "dependency_installation": "not_performed",
            "github_actions": "not_triggered",
            "hardware_or_hil": "not_performed",
        },
        "python": sys.version,
        "products": {},
    }

    for label, repo in paths.items():
        item = {"path": str(repo), "status": "NOT_RUN", "commit": None,
                "command": None, "returncode": None, "log": ""}
        if not repo.is_dir():
            item.update(status="SKIPPED_REPOSITORY_NOT_FOUND",
                        log="Repository directory not found; no clone/download attempted.")
            report["products"][label] = item
            continue

        git = shutil.which("git")
        if git:
            sha = run([git, "rev-parse", "HEAD"], repo, 30)
            if sha["returncode"] == 0:
                item["commit"] = sha["output"].strip()
            else:
                item["commit_probe"] = sha["output"].strip()

        pyproject = repo / "pyproject.toml"
        setup_cfg = repo / "setup.cfg"
        pytest_ini = repo / "pytest.ini"
        if not any(p.exists() for p in (pyproject, setup_cfg, pytest_ini)) and not (repo / "tests").is_dir():
            item.update(status="SKIPPED_NO_TEST_CONFIGURATION",
                        log="No recognized Python test configuration or tests directory.")
            report["products"][label] = item
            continue

        cmd = [sys.executable, "-m", "pytest", "-q"]
        item["command"] = cmd
        if args.dry_run:
            item.update(status="DISCOVERED_DRY_RUN", log=" ".join(cmd))
        else:
            result = run(cmd, repo, args.timeout)
            item["returncode"] = result["returncode"]
            item["log"] = result["output"]
            item["status"] = "PASS" if result["returncode"] == 0 else (
                "FAIL" if result["returncode"] != 127 else "NOT_RUN_PYTEST_UNAVAILABLE"
            )
        report["products"][label] = item

    json_path = outdir / f"pui89-native-test-results-{stamp}.json"
    text_path = outdir / f"pui89-native-test-results-{stamp}.txt"
    json_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    lines = [
        "PUI89 SIX-PRODUCT NATIVE TEST RUN",
        f"UTC: {report['timestamp_utc']}",
        "Network/dependency installation/GitHub Actions/HIL: NOT USED",
        "",
    ]
    for label, item in report["products"].items():
        lines.extend([
            f"[{item['status']}] {label}",
            f"  path: {item['path']}",
            f"  commit: {item.get('commit') or 'UNAVAILABLE'}",
            f"  command: {' '.join(item['command']) if item['command'] else 'NOT RUN'}",
            f"  exit: {item['returncode'] if item['returncode'] is not None else 'N/A'}",
            item["log"].rstrip(),
            "",
        ])
    text_path.write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    print(f"JSON: {json_path}")
    print(f"TEXT: {text_path}")

    statuses = [v["status"] for v in report["products"].values()]
    return 1 if any(s == "FAIL" for s in statuses) else 0


if __name__ == "__main__":
    raise SystemExit(main())

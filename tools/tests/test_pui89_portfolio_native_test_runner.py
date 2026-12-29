"""Stdlib smoke tests for the offline PUI89 portfolio runner."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RUNNER = Path(__file__).resolve().parents[1] / "pui89_portfolio_native_test_runner.py"
PRODUCT_DIRS = (
    "AI-Home-Safety-Robot",
    "AI-Mobile-Assistant-Robot",
    "PUI89-All-Terrain-Inspection-Robot",
    "PUI89-AI-Global-SUV",
    "AI-Step-Through-Scooter",
    "Coconut-Harvest-AI",
)


class PortfolioRunnerSmokeTests(unittest.TestCase):
    def test_dry_run_discovers_all_six_without_running_pytest(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for name in PRODUCT_DIRS:
                repo = root / name
                (repo / "tests").mkdir(parents=True)
                (repo / "pyproject.toml").write_text(
                    "[tool.pytest.ini_options]\ntestpaths=['tests']\n",
                    encoding="utf-8",
                )
            result = subprocess.run(
                [sys.executable, str(RUNNER), "--root", str(root), "--dry-run"],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            report_path = next((root / "artifacts/pui89-native-tests").glob("*.json"))
            report = json.loads(report_path.read_text(encoding="utf-8"))
            self.assertEqual(len(report["products"]), 6)
            self.assertTrue(all(
                item["status"] == "DISCOVERED_DRY_RUN"
                for item in report["products"].values()
            ))
            self.assertTrue(all(
                item["command"][-2:] == ["pytest", "-q"]
                for item in report["products"].values()
            ))

    def test_missing_repositories_are_skipped_not_passed(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            result = subprocess.run(
                [sys.executable, str(RUNNER), "--root", str(root), "--dry-run"],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            report_path = next((root / "artifacts/pui89-native-tests").glob("*.json"))
            report = json.loads(report_path.read_text(encoding="utf-8"))
            self.assertTrue(all(
                item["status"] == "SKIPPED_REPOSITORY_NOT_FOUND"
                for item in report["products"].values()
            ))


if __name__ == "__main__":
    unittest.main()

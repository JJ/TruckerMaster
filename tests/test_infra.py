import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MIN_COVERAGE = 45

class TestInfra(unittest.TestCase):
    @classmethod
    def setUpClass(test_case) -> None:
        test_case.config = tomllib.loads(
            (ROOT / "pyproject.toml").read_text(encoding="utf-8")
        )

    def test_constante_en_pyproject(self) -> None:
        report = self.config["tool"]["coverage"]["report"]
        self.assertIn("fail_under", report)
        self.assertGreaterEqual(report["fail_under"], MIN_COVERAGE)
        self.assertNotIn(
            "--cov-fail-under", self.config["tool"]["taskipy"]["tasks"]["test"]
        )

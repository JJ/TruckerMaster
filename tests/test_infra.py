import tomllib
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
MIN_COVERAGE = 45


def _read_config() -> dict[str, Any]:
    return tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))


def test_constante_en_pyproject() -> None:
    config = _read_config()
    report = config["tool"]["coverage"]["report"]

    assert "fail_under" in report
    assert report["fail_under"] >= MIN_COVERAGE
    assert "--cov-fail-under" not in config["tool"]["taskipy"]["tasks"]["test"]

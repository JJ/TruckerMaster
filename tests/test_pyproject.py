import tomllib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_coverage_threshold_is_defined_in_pyproject() -> None:
    config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))

    assert config["tool"]["coverage"]["report"]["fail_under"] == 45
    assert "--cov-fail-under" not in config["tool"]["taskipy"]["tasks"]["test"]

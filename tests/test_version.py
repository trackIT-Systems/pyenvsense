from pathlib import Path
import re
import tomllib

from pyenvsense import __version__

REPO = Path(__file__).resolve().parents[1]


def test_version_is_semver() -> None:
    assert re.fullmatch(r"\d+\.\d+\.\d+", __version__)


def test_installed_version_matches_pyproject() -> None:
    with (REPO / "pyproject.toml").open("rb") as f:
        assert __version__ == tomllib.load(f)["project"]["version"]


def test_changelog_contains_current_version() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text(encoding="utf-8")
    assert f"## [{__version__}]" in changelog
    assert "## [Unreleased]" in changelog

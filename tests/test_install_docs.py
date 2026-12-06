"""Contract checks for the documented standard installation path."""

from pathlib import Path

REPO_ROOT = Path(__file__).parents[1]


def test_readme_and_install_guide_use_the_standard_cli_path() -> None:
    for name in ("README.md", "install.md"):
        text = (REPO_ROOT / name).read_text(encoding="utf-8")
        assert "dccmcp --version" in text
        assert "dccmcp install --dcc-type roblox-studio --execute" in text
        assert "dccmcp list" in text


def test_source_install_is_scoped_as_a_supplement() -> None:
    assert "### Host-side supplement" in (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    assert "remains a host-side supplement" in (REPO_ROOT / "install.md").read_text(encoding="utf-8")


def test_core_baseline_is_documented() -> None:
    for name in ("README.md", "install.md", "pyproject.toml"):
        text = (REPO_ROOT / name).read_text(encoding="utf-8")
        assert "dcc-mcp-core>=0.22.2,<0.23.0" in text

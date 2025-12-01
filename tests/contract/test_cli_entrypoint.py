import subprocess
from pathlib import Path

from tests.packaging.utils import build_wheel, install_wheel


def test_cli_help_after_install(tmp_path: Path):
    wheel = build_wheel(tmp_path / "dist")
    venv_python = install_wheel(wheel, tmp_path)
    cli_bin = venv_python.parent / "grpadtolocal"

    result = subprocess.run([str(cli_bin), "--help"], capture_output=True, text=True)
    assert result.returncode == 0
    assert "grpadtolocal" in result.stdout.lower()


def test_cli_missing_required_args_returns_error(tmp_path: Path):
    wheel = build_wheel(tmp_path / "dist-missing")
    venv_python = install_wheel(wheel, tmp_path / "alt")
    cli_bin = venv_python.parent / "grpadtolocal"

    result = subprocess.run([str(cli_bin), "--mode", "preview"], capture_output=True, text=True)
    assert result.returncode != 0
    assert "usage" in result.stderr.lower() or "error" in result.stderr.lower()

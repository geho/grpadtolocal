import subprocess
from pathlib import Path

from tests.packaging.utils import build_wheel, install_wheel


def test_wheel_installs_and_cli_runs_help(tmp_path):
    dist_dir = tmp_path / "dist"
    wheel = build_wheel(dist_dir)

    venv_python = install_wheel(wheel, tmp_path)
    cli_bin = venv_python.parent / "grpadtolocal"

    result = subprocess.run([str(cli_bin), "--help"], capture_output=True, text=True)

    assert result.returncode == 0
    assert "grpadtolocal" in result.stdout.lower()

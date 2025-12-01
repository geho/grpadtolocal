import subprocess
import sys
from pathlib import Path


def build_wheel(dist_dir: Path) -> Path:
    dist_dir.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [sys.executable, "-m", "build", "--wheel", "--no-isolation", "--outdir", str(dist_dir)],
        check=True,
        capture_output=True,
        text=True,
    )
    wheels = sorted(dist_dir.glob("grpadtolocal-*.whl"))
    if not wheels:
        raise AssertionError("Wheel was not produced")
    return wheels[-1]


def create_venv(venv_dir: Path) -> Path:
    subprocess.run([sys.executable, "-m", "venv", "--system-site-packages", str(venv_dir)], check=True)
    return venv_dir / "bin" / "python"


def install_wheel(wheel: Path, work_dir: Path) -> Path:
    venv_python = create_venv(work_dir / "venv")
    pip_bin = venv_python.parent / "pip"
    # Use system site packages and avoid re-fetching deps when available.
    subprocess.run([str(pip_bin), "install", "--no-deps", str(wheel)], check=True)
    return venv_python

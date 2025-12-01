import zipfile
from pathlib import Path

from tests.packaging.utils import build_wheel


def test_wheel_contains_metadata_and_entrypoint(tmp_path):
    wheel = build_wheel(tmp_path / "dist")

    with zipfile.ZipFile(wheel, "r") as zf:
        names = zf.namelist()
        dist_info = [n for n in names if n.endswith(".dist-info/METADATA")]
        assert dist_info, "METADATA file missing from wheel"
        metadata_text = zf.read(dist_info[0]).decode()
        assert "Name: grpadtolocal" in metadata_text
        assert "Requires-Python: >=3.11" in metadata_text
        assert "Requires-Dist: ldap3" in metadata_text

        entry_points = [n for n in names if n.endswith(".dist-info/entry_points.txt")]
        assert entry_points, "entry_points.txt missing from wheel"
        entry_text = zf.read(entry_points[0]).decode()
        assert "grpadtolocal = grpadtolocal.cli.main:main" in entry_text

        assert any(name.endswith("LICENSE") for name in names), "LICENSE not packaged in wheel"

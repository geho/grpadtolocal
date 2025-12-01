import json
from pathlib import Path

from grpadtolocal.config.io import load_config, save_config


def test_save_and_load_yaml(tmp_path: Path):
    data = {"sources": ["GroupA"], "target": "localgroup", "mode": "preview"}
    path = tmp_path / "cfg.yaml"
    save_config(data, str(path))
    loaded = load_config(str(path))
    assert loaded == data


def test_save_and_load_json(tmp_path: Path):
    data = {"sources": ["GroupA"], "target": "localgroup", "mode": "apply"}
    path = tmp_path / "cfg.json"
    save_config(data, str(path))
    loaded = load_config(str(path))
    assert loaded == data

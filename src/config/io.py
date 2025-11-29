import json
import os
from pathlib import Path
from typing import Any, Dict

import yaml


def load_config(path: str) -> Dict[str, Any]:
    """
    Load configuration from YAML or JSON based on file extension.
    """
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"Config file not found: {path}")

    suffix = file_path.suffix.lower()
    with file_path.open("r", encoding="utf-8") as fp:
        if suffix in {".yaml", ".yml"}:
            return yaml.safe_load(fp) or {}
        return json.load(fp)


def save_config(config: Dict[str, Any], path: str) -> None:
    """
    Save configuration to YAML or JSON based on file extension.
    """
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    suffix = file_path.suffix.lower()

    with file_path.open("w", encoding="utf-8") as fp:
        if suffix in {".yaml", ".yml"}:
            yaml.safe_dump(config, fp, sort_keys=True)
        else:
            json.dump(config, fp, indent=2, sort_keys=True)

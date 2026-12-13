"""Load configuration from config.yaml."""

from pathlib import Path

import yaml


def load_config(path: str | Path = "config.yaml") -> dict:
    """Load and return the YAML configuration."""
    with Path(path).open() as f:
        return yaml.safe_load(f) or {}

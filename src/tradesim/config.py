from pathlib import Path

import yaml


def load_settings(path: Path = Path("config/settings.yaml")) -> dict:
    """Read simulation settings from YAML."""
    with path.open() as file:
        return yaml.safe_load(file)


def load_universe(path: Path = Path("config/universe.yaml")) -> dict:
    """Read the trading universe from YAML."""
    with path.open() as file:
        return yaml.safe_load(file)

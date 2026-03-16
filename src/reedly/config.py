"""Configuration file management for Reedly."""

import json
from pathlib import Path

CONFIG_DIR = Path.home() / ".config" / "reedly"
CONFIG_FILE = CONFIG_DIR / "config.json"


def _load_config() -> dict:
    if CONFIG_FILE.exists():
        return json.loads(CONFIG_FILE.read_text())
    return {}


def _save_config(config: dict) -> None:
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    CONFIG_FILE.write_text(json.dumps(config, indent=2))


def get_token() -> str | None:
    return _load_config().get("token")


def set_token(token: str) -> None:
    config = _load_config()
    config["token"] = token
    _save_config(config)


def delete_token() -> None:
    config = _load_config()
    config.pop("token", None)
    _save_config(config)

# === Stage 52: Настройки из окружения ===
# Project: FlowerShop
import os
from pathlib import Path


PROJECT_PREFIX = "FLOWERSHOP"


def _build_env_key(name: str) -> str:
    return f"{PROJECT_PREFIX}_{name.upper()}"


def load_project_settings() -> dict:
    """Load FlowerShop settings from environment variables.

    All keys are prefixed with the project prefix. Values are parsed
    as strings; numeric-like values are converted to int or float.
    """
    settings: dict[str, str] = {}
    for key, value in os.environ.items():
        if not key.startswith(PROJECT_PREFIX + "_"):
            continue
        settings[key[len(PROJECT_PREFIX) + 1:].lower()] = value
    return settings


def get_setting(name: str, default: str = "") -> str:
    return load_project_settings().get(name, default)


def get_int_setting(name: str, default: int = 0) -> int:
    raw = get_setting(name)
    if raw == "" or raw is None:
        return default
    try:
        return int(raw)
    except ValueError:
        return default


def get_float_setting(name: str, default: float = 0.0) -> float:
    raw = get_setting(name)
    if raw == "" or raw is None:
        return default
    try:
        return float(raw)
    except ValueError:
        return default


def get_bool_setting(name: str, default: bool = False) -> bool:
    raw = get_setting(name).strip().lower()
    if raw in ("1", "true", "yes", "on"):
        return True
    if raw in ("0", "false", "no", "off"):
        return False
    return default


def get_list_setting(name: str, default: list = None) -> list:
    raw = get_setting(name)
    if raw == "" or raw is None:
        return list(default) if default is not None else []
    return [item.strip() for item in raw.split(",") if item.strip()]


def get_path_setting(name: str, default: str = "") -> Path:
    return Path(get_setting(name, default))


def get_duration_days(name: str, default: int = 0) -> int:
    """Read a freshness window (in days) from the environment."""
    return get_int_setting(name, default)


def get_price(name: str, default: float = 0.0) -> float:
    """Read a monetary value (e.g. bouquet price) from the environment."""
    return get_float_setting(name, default)


def get_bouquet_name(name: str, default: str = "") -> str:
    return get_setting(name, default)


if __name__ == "__main__":
    for key, value in load_project_settings().items():
        print(f"{key} = {value!r}")

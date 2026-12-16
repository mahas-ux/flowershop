# === Stage 43: Загрузка из файла ===
# Project: FlowerShop
import json
import os
import logging

logger = logging.getLogger("FlowerShop")


def load_state(path):
    """Load shop state from a JSON file.

    Returns a dict. Handles a missing file (returns empty state) and a
    corrupt file (returns empty state with a logged warning).
    """
    empty_state = _default_state()

    if not os.path.exists(path):
        logger.warning("State file %r not found; starting with empty state.", path)
        return empty_state

    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError) as error:
        logger.warning("State file %r is damaged (%s); starting with empty state.", path, error)
        return empty_state

    if not isinstance(data, dict):
        logger.warning("State file %r has unexpected format; starting with empty state.", path)
        return empty_state

    data.setdefault("bouquets", [])
    data.setdefault("flowers", {})
    data.setdefault("supplies", [])
    data.setdefault("settings", {})
    return data


def _default_state():
    return {
        "bouquets": [],
        "flowers": {},
        "supplies": [],
        "settings": {},
    }

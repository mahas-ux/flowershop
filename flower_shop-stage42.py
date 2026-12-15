# === Stage 42: Сохранение в файл ===
# Project: FlowerShop
import json
import os
import tempfile


def atomic_write_json(path, data):
    """Write JSON to path atomically using a temporary file."""
    directory = os.path.dirname(os.path.abspath(path))
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".tmp_", suffix=".json")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as tmp_file:
            json.dump(data, tmp_file, ensure_ascii=False, indent=2)
            tmp_file.flush()
            os.fsync(tmp_file.fileno())
        os.replace(tmp_path, path)
        return True
    except Exception:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
        raise


def load_state(path, default):
    """Load state from JSON file, returning default if missing or invalid."""
    if not os.path.exists(path):
        return default
    try:
        with open(path, "r", encoding="utf-8") as json_file:
            return json.load(json_file)
    except (json.JSONDecodeError, OSError):
        return default


def save_state(path, state):
    """Persist state to path with atomic write; return True on success."""
    atomic_write_json(path, state)
    return True

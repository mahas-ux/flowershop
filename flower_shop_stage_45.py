# === Stage 45: Восстановление из копии ===
# Project: FlowerShop
import json
import os
from datetime import datetime


def validate_backup_structure(backup_path):
    """Check that the backup file exists and contains valid data."""
    if not os.path.exists(backup_path):
        raise FileNotFoundError(f"Backup file not found: {backup_path}")
    if not os.path.isfile(backup_path):
        raise ValueError(f"Backup path is not a file: {backup_path}")

    with open(backup_path, "r", encoding="utf-8") as backup_file:
        data = json.load(backup_file)

    if not isinstance(data, dict):
        raise ValueError("Backup data must be a JSON object")

    required_keys = {"bouquets", "flowers"}
    missing_keys = required_keys - set(data.keys())
    if missing_keys:
        raise ValueError(f"Backup missing required sections: {sorted(missing_keys)}")

    if not isinstance(data["bouquets"], list):
        raise ValueError("'bouquets' must be a list")
    if not isinstance(data["flowers"], list):
        raise ValueError("'flowers' must be a list")

    bouquet_keys = {"name", "composition", "price", "assembled_at"}
    for index, bouquet in enumerate(data["bouquets"]):
        if not isinstance(bouquet, dict):
            raise ValueError(f"Bouquet #{index} must be an object")
        missing = bouquet_keys - set(bouquet.keys())
        if missing:
            raise ValueError(f"Bouquet #{index} missing fields: {sorted(missing)}")

    flower_keys = {"name", "type", "quantity", "added_at"}
    for index, flower in enumerate(data["flowers"]):
        if not isinstance(flower, dict):
            raise ValueError(f"Flower #{index} must be an object")
        missing = flower_keys - set(flower.keys())
        if missing:
            raise ValueError(f"Flower #{index} missing fields: {sorted(missing)}")

    return data


def restore_from_backup(backup_path):
    """Restore the shop state from a validated backup file."""
    data = validate_backup_structure(backup_path)

    bouquets = []
    for bouquet in data["bouquets"]:
        bouquets.append({
            "name": bouquet["name"],
            "composition": list(bouquet["composition"]),
            "price": float(bouquet["price"]),
            "assembled_at": bouquet["assembled_at"],
        })

    flowers = []
    for flower in data["flowers"]:
        flowers.append({
            "name": flower["name"],
            "type": flower["type"],
            "quantity": int(flower["quantity"]),
            "added_at": flower["added_at"],
        })

    return {"bouquets": bouquets, "flowers": flowers}


def save_backup(state, backup_path):
    """Write the current shop state to a backup file."""
    with open(backup_path, "w", encoding="utf-8") as backup_file:
        json.dump(state, backup_file, ensure_ascii=False, indent=2)

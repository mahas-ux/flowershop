# === Stage 44: Ротация резервных копий ===
# Project: FlowerShop
"""FlowerShop backup module with rotation: keep only the last N backups."""

import os
import shutil
from datetime import datetime


def backup_data(data_path, backup_dir, max_backups):
    """Create a timestamped backup of the data file and rotate old copies.

    Keeps only the most recent ``max_backups`` files in ``backup_dir``.
    Returns the list of backup file paths that remain after rotation.
    """
    if not os.path.exists(data_path):
        return []

    os.makedirs(backup_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"backup_{timestamp}.json"
    backup_path = os.path.join(backup_dir, backup_name)
    shutil.copy2(data_path, backup_path)

    files = [
        f for f in os.listdir(backup_dir)
        if f.startswith("backup_") and f.endswith(".json")
    ]
    files.sort(reverse=True)

    if max_backups is not None and len(files) > max_backups:
        for stale in files[max_backups:]:
            os.remove(os.path.join(backup_dir, stale))

    return sorted(files)


def list_backups(backup_dir):
    """Return the sorted list of backup file names in the backup directory."""
    if not os.path.isdir(backup_dir):
        return []
    return sorted(
        f for f in os.listdir(backup_dir)
        if f.startswith("backup_") and f.endswith(".json")
    )


def remove_backup(backup_dir, filename):
    """Delete a single backup file by name. Returns True if removed."""
    path = os.path.join(backup_dir, filename)
    if os.path.exists(path):
        os.remove(path)
        return True
    return False


def prune_backups(backup_dir, max_backups):
    """Remove all backups except the newest ``max_backups`` copies."""
    files = list_backups(backup_dir)
    if max_backups is not None and len(files) > max_backups:
        for stale in files[max_backups:]:
            os.remove(os.path.join(backup_dir, stale))
    return list_backups(backup_dir)

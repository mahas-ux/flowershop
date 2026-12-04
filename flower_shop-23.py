# === Stage 23: История изменений ===
# Project: FlowerShop
from datetime import datetime


class BouquetChange:
    """One recorded modification of a bouquet."""

    def __init__(self, change_type, field, old_value, new_value):
        self.change_type = change_type
        self.field = field
        self.old_value = old_value
        self.new_value = new_value
        self.timestamp = datetime.now()

    def to_dict(self):
        return {
            "change_type": self.change_type,
            "field": self.field,
            "old_value": self.old_value,
            "new_value": self.new_value,
            "timestamp": self.timestamp.isoformat(),
        }

    @staticmethod
    def from_dict(data):
        return BouquetChange(
            change_type=data["change_type"],
            field=data["field"],
            old_value=data["old_value"],
            new_value=data["new_value"],
        )


class BouquetHistory:
    """Stores the history of changes for a single bouquet."""

    def __init__(self):
        self.changes = []

    def add_change(self, change):
        self.changes.append(change)

    def record(self, change_type, field, old_value, new_value):
        self.add_change(BouquetChange(change_type, field, old_value, new_value))

    def get_changes(self):
        return [change.to_dict() for change in self.changes]

    def get_changes_after(self, timestamp):
        return [
            change.to_dict()
            for change in self.changes
            if change.timestamp > timestamp
        ]

    def clear(self):
        self.changes = []

    def __len__(self):
        return len(self.changes)


def make_change(change_type, field, old_value, new_value):
    return BouquetChange(change_type, field, old_value, new_value)


def format_change_summary(change):
    return (
        f"[{change.timestamp:%Y-%m-%d %H:%M:%S}] {change.change_type}: "
        f"{change.field} {change.old_value!r} -> {change.new_value!r}"
    )


def print_history(history, limit=None):
    if not history.changes:
        print("No changes recorded.")
        return
    entries = history.get_changes()
    if limit is not None:
        entries = entries[-limit:]
    for entry in reversed(entries):
        print(format_change_summary(entry))

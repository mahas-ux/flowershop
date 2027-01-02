# === Stage 68: Ближайшая неделя ===
# Project: FlowerShop
from datetime import date, timedelta
from collections import OrderedDict


def build_flower_schedule(store, horizon_days=7, today=None):
    """Return an OrderedDict grouping flowers by date within the horizon.

    The schedule walks forward day by day from *today* and, for each day,
    lists every flower whose freshness expires on (or after) that day but
    before the horizon ends. Flowers already expired before *today* are
    skipped. The result is keyed by date so the caller can iterate in order.
    """
    if today is None:
        today = date.today()

    days = OrderedDict()
    for offset in range(horizon_days):
        current = today + timedelta(days=offset)
        entries = []
        for flower in store["flowers"]:
            if flower["expiry"] < today:
                continue
            if flower["expiry"] >= current + timedelta(days=horizon_days):
                continue
            entries.append((flower["id"], flower["name"], flower["expiry"]))
        days[str(current)] = entries

    return days


def render_flower_schedule(schedule, horizon_days=7):
    """Render the grouped schedule as a short human-readable report."""
    today = date.today()
    horizon_end = today + timedelta(days=horizon_days)

    lines = [f"Flower freshness schedule ({today} .. {horizon_end})"]
    lines.append("=" * 60)

    if not schedule:
        lines.append("No flowers within the horizon.")
        return "\n".join(lines)

    for key, entries in schedule.items():
        day = date.fromisoformat(key)
        lines.append(f"\n{day.isoformat()} ({len(entries)}):")
        for flower_id, name, expiry in entries:
            lines.append(f"  - {name} (id={flower_id}, expires {expiry.isoformat()})")

    return "\n".join(lines)


def summarize_flower_schedule(schedule):
    """Return a compact dict with per-day counts and the total number."""
    counts = OrderedDict()
    total = 0
    for key, entries in schedule.items():
        count = len(entries)
        counts[key] = count
        total += count
    return {"by_day": counts, "total": total}


def find_urgent_flowers(schedule, threshold_days=2):
    """Return flowers expiring within *threshold_days* from today."""
    today = date.today()
    urgent = []
    for key, entries in schedule.items():
        day = date.fromisoformat(key)
        if (day - today).days <= threshold_days:
            for flower_id, name, expiry in entries:
                urgent.append((flower_id, name, expiry))
    return urgent


if __name__ == "__main__":
    sample_store = {
        "flowers": [
            {"id": "f1", "name": "Roses", "expiry": "2025-07-10"},
            {"id": "f2", "name": "Tulips", "expiry": "2025-07-12"},
            {"id": "f3", "name": "Lilies", "expiry": "2025-07-14"},
            {"id": "f4", "name": "Orchids", "expiry": "2025-06-28"},
        ]
    }

    schedule = build_flower_schedule(sample_store)
    print(render_flower_schedule(schedule))
    print()
    summary = summarize_flower_schedule(schedule)
    print(f"Total flowers in horizon: {summary['total']}")
    print()
    urgent = find_urgent_flowers(schedule, threshold_days=3)
    if urgent:
        print("Urgent (within 3 days):")
        for flower_id, name, expiry in urgent:
            print(f"  - {name} (id={flower_id}, expires {expiry.isoformat()})")
    else:
        print("No urgent flowers.")

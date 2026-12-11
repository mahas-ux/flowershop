# === Stage 32: Прогноз сроков ===
# Project: FlowerShop
from datetime import datetime, timedelta


def average_remaining_life(intervals, now):
    """Return the average of the given intervals as timedelta."""
    if not intervals:
        return timedelta(days=0)
    total = timedelta(0)
    for interval in intervals:
        total += _as_timedelta(interval)
    return total / len(intervals)


def _as_timedelta(value):
    """Convert a value (timedelta, int days, or str 'Xd') to timedelta."""
    if isinstance(value, timedelta):
        return value
    if isinstance(value, (int, float)):
        return timedelta(days=float(value))
    text = str(value).strip().lower()
    sign = 1
    if text.startswith("-"):
        sign = -1
        text = text[1:]
    elif text.startswith("+"):
        text = text[1:]
    days = ""
    for char in text:
        if char.isdigit():
            days += char
        else:
            break
    return timedelta(days=sign * int(days)) if days else timedelta(0)


def project_expiry_date(intervals, now=None):
    """Project the nearest expiry date from previous intervals."""
    if now is None:
        now = datetime.now()
    avg_remaining = average_remaining_life(intervals, now)
    return now + avg_remaining


def project_expiry_dates(intervals, now=None, count=1):
    """Project the nearest expiry dates for the next `count` occurrences."""
    if now is None:
        now = datetime.now()
    avg_remaining = average_remaining_life(intervals, now)
    return [now + avg_remaining + timedelta(days=i) for i in range(count)]


def project_expiry_range(intervals, now=None):
    """Return a (start, end) range based on min and max of previous intervals."""
    if now is None:
        now = datetime.now()
    durations = [_as_timedelta(interval) for interval in intervals]
    if not durations:
        return now, now
    earliest = now + min(durations)
    latest = now + max(durations)
    return earliest, latest


def forecast(intervals, now=None):
    """Return a simple forecast dict with date, earliest, latest, and average."""
    if now is None:
        now = datetime.now()
    durations = [_as_timedelta(interval) for interval in intervals]
    avg = average_remaining_life(intervals, now)
    earliest = now + min(durations) if durations else now
    latest = now + max(durations) if durations else now
    return {
        "date": now + avg,
        "earliest": earliest,
        "latest": latest,
        "average": avg,
    }

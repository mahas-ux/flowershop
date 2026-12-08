# === Stage 28: Свежесть цветов ===
# Project: FlowerShop
"""
Stage 28 of 83 for FlowerShop: assess flower freshness by delivery date and flower type.
This module is self-contained and relies only on the standard library.
"""

from datetime import date

# Freshness window (in days) for each flower type.
FRESHNESS_WINDOWS = {
    "tulip": 14,
    "rose": 10,
    "sunflower": 7,
    "daisy": 12,
    "orchid": 21,
}


class Flower:
    """A single flower with delivery information and a type."""

    def __init__(self, name, flower_type, delivery_date):
        self.name = name
        self.flower_type = flower_type
        self.delivery_date = delivery_date


def freshness_window(flower_type):
    """Return the freshness window (days) for a given flower type.

    Defaults to 7 days when the type is unknown.
    """
    return FRESHNESS_WINDOWS.get(flower_type, 7)


def assess_freshness(flower, today):
    """Assess the freshness of a flower given today's date.

    Returns a tuple (status, days_left) where status is one of
    'fresh', 'expiring', 'expired'.
    """
    window = freshness_window(flower.flower_type)
    age = (today - flower.delivery_date).days
    if age < 0:
        return "unknown", 0
    if age >= window:
        return "expired", age - window
    if age >= window - 3:
        return "expiring", window - age
    return "fresh", window - age


def assess_flowers(flowers, today):
    """Assess freshness for a collection of flowers.

    Returns a list of (name, status, days_left) tuples.
    """
    results = []
    for flower in flowers:
        status, days_left = assess_freshness(flower, today)
        results.append((flower.name, status, days_left))
    return results


if __name__ == "__main__":
    today = date(2025, 1, 10)
    sample = [
        Flower("tulip", "tulip", date(2025, 1, 1)),
        Flower("rose", "rose", date(2025, 1, 5)),
        Flower("sunflower", "sunflower", date(2025, 1, 8)),
    ]
    for name, status, days_left in assess_flowers(sample, today):
        print(f"{name}: {status}, {days_left} days left")

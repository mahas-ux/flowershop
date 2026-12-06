# === Stage 25: Общая сводка ===
# Project: FlowerShop
from collections import Counter


def summarize_bouquets(bouquets):
    """Return a summary of all bouquets: count, composition distribution, and the freshest records."""
    if not bouquets:
        return {
            "total": 0,
            "by_composition": {},
            "freshest": [],
        }

    by_composition = Counter()
    for bouquet in bouquets:
        by_composition[get_composition(bouquet)] += 1

    freshest = sorted(bouquets, key=lambda b: get_assembled_date(b), reverse=True)[:10]

    return {
        "total": len(bouquets),
        "by_composition": dict(by_composition),
        "freshest": freshest,
    }


def get_composition(bouquet):
    """Return the composition (list of flowers) of a bouquet as a normalized string key."""
    flowers = bouquet.get("flowers", [])
    return ",".join(str(flower) for flower in flowers)


def get_assembled_date(bouquet):
    """Return the assembly date of a bouquet as a comparable value."""
    return bouquet.get("assembled_at")

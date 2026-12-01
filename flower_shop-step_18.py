# === Stage 18: Слияние записей ===
# Project: FlowerShop
def merge_bouquets(bouquets, tiebreak="first"):
    """Merge two bouquet records field by field, picking a winner per field.

    bouquets: list of at least two bouquet records (dicts).
    Returns a new merged bouquet dict.
    """
    if len(bouquets) < 2:
        raise ValueError("merge_bouquets requires at least two records")

    first, second = bouquets[0], bouquets[1]
    merged = {}

    for field in set(first) | set(second):
        value1 = first.get(field)
        value2 = second.get(field)

        if value1 == value2:
            merged[field] = value1
            continue

        if tiebreak == "first":
            merged[field] = value1
        elif tiebreak == "second":
            merged[field] = value2
        else:
            merged[field] = _pick_fresh(value1, value2)

    return merged


def _pick_fresh(value1, value2):
    """Choose the record whose assembly date is more recent.

    Used for the freshness-sensitive field 'assembled_at'.
    """
    if isinstance(value1, str) and isinstance(value2, str):
        return value1 if value1 >= value2 else value2
    return value1 if value1 is not None else value2


if __name__ == "__main__":
    bouquet_a = {
        "name": "Spring Bloom",
        "flowers": "roses, tulips",
        "price": 45.0,
        "assembled_at": "2024-05-01",
    }
    bouquet_b = {
        "name": "Summer Radiance",
        "flowers": "lilies, sunflowers",
        "price": 55.0,
        "assembled_at": "2024-05-02",
    }

    merged = merge_bouquets([bouquet_a, bouquet_b], tiebreak="first")
    print(merged)

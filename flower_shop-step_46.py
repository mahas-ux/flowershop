# === Stage 46: Миграции схемы ===
# Project: FlowerShop
from datetime import date


def migrate_to_v1(bouquets):
    """V0 -> V1: introduce assembly date field."""
    result = []
    for bouquet in bouquets:
        if "assembled_on" not in bouquet:
            bouquet["assembled_on"] = date.today()
        result.append(bouquet)
    return result


def migrate_to_v2(bouquets):
    """V1 -> V2: add freshness_status derived from age."""
    result = []
    today = date.today()
    for bouquet in bouquets:
        bouquet["freshness_status"] = _compute_status(bouquet["assembled_on"], today)
        result.append(bouquet)
    return result


def migrate_to_v3(bouquets):
    """V2 -> V3: replace status string with numeric code."""
    result = []
    for bouquet in bouquets:
        bouquet["freshness_code"] = _status_to_code(bouquet["freshness_status"])
        result.append(bouquet)
    return result


def _compute_status(assembled_on, today):
    age_days = (today - assembled_on).days
    if age_days <= 2:
        return "fresh"
    if age_days <= 5:
        return "aging"
    return "withering"


def _status_to_code(status):
    mapping = {"fresh": 1, "aging": 2, "withering": 3}
    return mapping.get(status, 0)


def apply_migrations(bouquets):
    """Run the full migration chain V0 -> V1 -> V2 -> V3."""
    bouquets = migrate_to_v1(bouquets)
    bouquets = migrate_to_v2(bouquets)
    bouquets = migrate_to_v3(bouquets)
    return bouquets

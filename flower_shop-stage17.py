# === Stage 17: Поиск дубликатов ===
# Project: FlowerShop
from typing import Dict, List, Optional


def normalize_text(value: Optional[str]) -> str:
    if value is None:
        return ""
    return " ".join(str(value).strip().lower().split())


def normalize_price(value) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def normalize_composition(value) -> List[str]:
    if value is None:
        return []
    if isinstance(value, str):
        return normalize_text(value).split()
    if isinstance(value, (list, tuple, set)):
        return [normalize_text(item) for item in value if normalize_text(item)]
    return []


def bouquet_key(bouquet: Dict) -> tuple:
    return (
        normalize_text(bouquet.get("name")),
        normalize_composition(bouquet.get("composition")),
        normalize_price(bouquet.get("price")),
    )


def find_duplicate_bouquets(bouquets: List[Dict]) -> List[List[Dict]]:
    groups: Dict[tuple, List[int]] = {}
    for index, bouquet in enumerate(bouquets):
        key = bouquet_key(bouquet)
        groups.setdefault(key, []).append(index)
    duplicates = []
    for indices in groups.values():
        if len(indices) > 1:
            duplicates.append([bouquets[i] for i in indices])
    return duplicates


def summarize_duplicates(bouquets: List[Dict]) -> Dict:
    duplicates = find_duplicate_bouquets(bouquets)
    report = {
        "total_bouquets": len(bouquets),
        "unique_keys": len({bouquet_key(b) for b in bouquets}),
        "duplicate_groups": len(duplicates),
        "duplicate_groups_detail": [
            {
                "name": bouquet.get("name"),
                "composition": bouquet.get("composition"),
                "price": bouquet.get("price"),
                "assembled_on": bouquet.get("assembled_on"),
            }
            for group in duplicates
            for bouquet in group
        ],
    }
    return report

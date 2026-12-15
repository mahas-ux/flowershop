# === Stage 41: Импорт из CSV ===
# Project: FlowerShop
from typing import List, Dict, Optional

import csv
from io import StringIO


def parse_csv_bouquets(csv_text: str) -> List[Dict[str, str]]:
    """
    Parse bouquets from a CSV string.

    Map headers to fields and skip empty lines.
    """
    reader = csv.DictReader(StringIO(csv_text))
    records = []

    for row in reader:
        if not row or all((value is None or value.strip() == "") for value in row.values()):
            continue
        records.append({key: value.strip() for key, value in row.items()})

    return records


def parse_csv_flowers(csv_text: str) -> List[Dict[str, str]]:
    """
    Parse flowers from a CSV string.

    Map headers to fields and skip empty lines.
    """
    reader = csv.DictReader(StringIO(csv_text))
    records = []

    for row in reader:
        if not row or all((value is None or value.strip() == "") for value in row.values()):
            continue
        records.append({key: value.strip() for key, value in row.items()})

    return records


if __name__ == "__main__":
    bouquet_csv = (
        "name,composition,price,assembled_at\n"
        "Roses,red roses,100,2024-01-01\n"
        "Tulips,yellow tulips,80,2024-01-02\n"
    )

    flower_csv = (
        "name,species,quantity,unit_price\n"
        "Rose,rosa,50,2.0\n"
        "Tulip,tulipa,30,2.67\n"
    )

    bouquets = parse_csv_bouquets(bouquet_csv)
    flowers = parse_csv_flowers(flower_csv)

    for bouquet in bouquets:
        print(bouquet)

    for flower in flowers:
        print(flower)

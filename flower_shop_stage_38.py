# === Stage 38: Экспорт в JSON ===
# Project: FlowerShop
import json


def build_bouquet_payload(bouquet):
    """Assemble a plain-dict representation of a bouquet entity."""
    bouquet_id = bouquet.get("id")
    flowers = bouquet.get("flowers", [])
    flower_ids = [f.get("id") for f in flowers if isinstance(f, dict) and f.get("id") is not None]
    return {
        "id": bouquet_id,
        "name": bouquet.get("name"),
        "composition": flower_ids,
        "price": bouquet.get("price"),
        "assembled_at": bouquet.get("assembled_at"),
    }


def serialize_flower_shop(data):
    """Serialize the shop data structure into a formatted JSON string.

    The output uses two-space indentation and sorted keys so that the
    resulting string is both human-readable and deterministic across runs.
    """
    bouquet_payloads = {
        bouquet.get("id"): build_bouquet_payload(bouquet)
        for bouquet in data.get("bouquets", [])
    }
    bouquet_list = [bouquet_payloads[bid] for bid in sorted(bouquet_payloads)]
    normalized_data = {
        "bouquets": bouquet_list,
        "flowers": data.get("flowers", []),
        "supplies": data.get("supplies", []),
        "write_offs": data.get("write_offs", []),
    }
    return json.dumps(normalized_data, indent=2, sort_keys=True, ensure_ascii=False)


def export_bouquets(bouquets):
    """Export only the bouquet records as a formatted JSON string."""
    payload = {bouquet.get("id"): build_bouquet_payload(bouquet) for bouquet in bouquets}
    bouquet_list = [payload[bid] for bid in sorted(payload)]
    return json.dumps({"bouquets": bouquet_list}, indent=2, sort_keys=True, ensure_ascii=False)


if __name__ == "__main__":
    sample_bouquets = [
        {
            "id": "B1001",
            "name": "Spring Breeze",
            "flowers": [{"id": "F2001", "name": "Roses"}, {"id": "F2002", "name": "Tulips"}],
            "price": 1290,
            "assembled_at": "2024-05-01T10:30:00",
        },
        {
            "id": "B1002",
            "name": "Evening Glow",
            "flowers": [{"id": "F2003", "name": "Lilies"}],
            "price": 1850,
            "assembled_at": "2024-05-02T15:45:00",
        },
    ]
    print(export_bouquets(sample_bouquets))

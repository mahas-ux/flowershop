# === Stage 39: Импорт из JSON ===
# Project: FlowerShop
import json
import datetime


def parse_supply_json(json_string, valid_bouquets):
    """Parse a JSON supply string and return accepted and rejected records."""
    accepted = []
    rejected = []

    try:
        data = json.loads(json_string)
    except json.JSONDecodeError as error:
        rejected.append({"reason": "invalid_json", "detail": str(error)})
        return accepted, rejected

    if isinstance(data, dict) and "records" in data:
        records = data["records"]
    elif isinstance(data, list):
        records = data
    else:
        rejected.append({"reason": "wrong_structure", "detail": "expected list or {records: [...]}"})
        return accepted, rejected

    if not isinstance(records, list):
        rejected.append({"reason": "wrong_records_type", "detail": "records must be a list"})
        return accepted, rejected

    for index, record in enumerate(records):
        try:
            bouquet = validate_record(record, valid_bouquets)
            if bouquet is None:
                rejected.append({
                    "reason": "invalid_record",
                    "index": index,
                    "detail": "bouquet does not exist in valid list"
                })
                continue
            accepted.append({
                "bouquet_id": bouquet["bouquet_id"],
                "bouquet_name": bouquet["bouquet_name"],
                "quantity": bouquet["quantity"],
                "unit_price": bouquet["unit_price"],
                "arrival_date": bouquet["arrival_date"],
                "total_value": bouquet["quantity"] * bouquet["unit_price"],
            })
        except (TypeError, ValueError) as error:
            rejected.append({
                "reason": "conversion_error",
                "index": index,
                "detail": str(error)
            })

    return accepted, rejected


def validate_record(record, valid_bouquets):
    if not isinstance(record, dict):
        return None

    bouquet_id = record.get("bouquet_id")
    bouquet_name = record.get("bouquet_name")
    quantity = record.get("quantity")
    unit_price = record.get("unit_price")
    arrival_date = record.get("arrival_date")

    if bouquet_id not in valid_bouquets:
        return None

    bouquet = valid_bouquets[bouquet_id]
    bouquet["bouquet_name"] = bouquet_name or bouquet["bouquet_name"]

    try:
        quantity = int(quantity)
        unit_price = float(unit_price)
    except (TypeError, ValueError):
        return None

    if quantity <= 0 or unit_price < 0:
        return None

    try:
        parsed_date = datetime.date.fromisoformat(arrival_date)
    except (TypeError, ValueError):
        return None

    bouquet["quantity"] = quantity
    bouquet["unit_price"] = unit_price
    bouquet["arrival_date"] = parsed_date.isoformat()

    return bouquet

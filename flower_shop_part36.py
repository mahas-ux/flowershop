# === Stage 36: Что требует внимания ===
# Project: FlowerShop
from datetime import date


class StaleBouquet:
    def __init__(self, bouquet_id, name, assembled_on, stale_since):
        self.bouquet_id = bouquet_id
        self.name = name
        self.assembled_on = assembled_on
        self.stale_since = stale_since


class StuckBouquet:
    def __init__(self, bouquet_id, name, assembled_on, stuck_since):
        self.bouquet_id = bouquet_id
        self.name = name
        self.assembled_on = assembled_on
        self.stuck_since = stuck_since


class IncompleteRecord:
    def __init__(self, record_type, identifier, missing_fields):
        self.record_type = record_type
        self.identifier = identifier
        self.missing_fields = missing_fields


def summarize_attention(bouquets, required_fields=("name", "composition", "price", "assembled_on")):
    stale = []
    stuck = []
    incomplete = []

    for bouquet in bouquets:
        bouquet_id = bouquet.get("bouquet_id")
        name = bouquet.get("name")
        assembled_on = bouquet.get("assembled_on")

        freshness_threshold = date.today() - __import__("datetime").timedelta(days=14)

        if assembled_on and assembled_on < freshness_threshold:
            stale.append(StaleBouquet(bouquet_id, name, assembled_on, freshness_threshold))

        if assembled_on and assembled_on == stuck_since(bouquet):
            stuck.append(StuckBouquet(bouquet_id, name, assembled_on, stuck_since(bouquet)))

        missing = [field for field in required_fields if not bouquet.get(field)]
        if missing:
            incomplete.append(IncompleteRecord("bouquet", bouquet_id, missing))

    return [stale, stuck, incomplete]


def stuck_since(bouquet):
    delivery = bouquet.get("delivered_on")
    return delivery if delivery else None

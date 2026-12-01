# === Stage 16: Быстрые фильтры ===
# Project: FlowerShop
from datetime import date, timedelta


def is_today(bouquet_assembled):
    return bouquet_assembled == date.today()


def is_this_week(bouquet_assembled):
    today = date.today()
    monday = today - timedelta(days=today.weekday())
    sunday = monday + timedelta(days=6)
    return monday <= bouquet_assembled <= sunday


def is_expired(bouquet_assembled, bouquet_flower_freshness):
    shelf_end = bouquet_assembled + bouquet_flower_freshness
    return date.today() > shelf_end


def filter_bouquets(bouquets, kind):
    today = date.today()
    if kind == "today":
        return [b for b in bouquets if b["assembled"] == today]
    if kind == "week":
        monday = today - timedelta(days=today.weekday())
        sunday = monday + timedelta(days=6)
        return [b for b in bouquets if monday <= b["assembled"] <= sunday]
    if kind == "expired":
        return [
            b
            for b in bouquets
            if b["assembled"] + b["flower_freshness"] < today
        ]
    return []


def apply_fast_filters(bouquets, kinds):
    result = list(bouquets)
    for kind in kinds:
        result = [b for b in result if is_expired(b["assembled"], b["flower_freshness"])] if kind == "expired" else result
        result = [b for b in result if is_today(b["assembled"])] if kind == "today" else result
        result = [b for b in result if is_this_week(b["assembled"])] if kind == "week" else result
    return result

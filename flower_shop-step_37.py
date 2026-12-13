# === Stage 37: Рекомендации ===
# Project: FlowerShop
from datetime import datetime, timezone


def _parse_date(value):
    if isinstance(value, datetime):
        return value
    if isinstance(value, str):
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    return None


def get_next_action(
    bouquets,
    deliveries,
    fresh_threshold_hours=48,
    now=None,
):
    """Recommend the single most useful next action for the shop.

    Prioritizes expired bouquet waste, then bouquet assembly backlog,
    then pending deliveries. Returns a dict describing the action.
    """
    if now is None:
        now = datetime.now(timezone.utc)

    bouquet_status = []
    for bouquet in bouquets:
        assembled_at = _parse_date(bouquet.get("assembled_at"))
        if assembled_at is None:
            continue
        age_hours = (now - assembled_at).total_seconds() / 3600.0
        if age_hours > fresh_threshold_hours:
            bouquet_status.append({
                "type": "waste",
                "title": "Dispose expired bouquet",
                "name": bouquet.get("name"),
                "age_hours": round(age_hours, 1),
                "priority": 1,
            })
        elif age_hours < 0:
            bouquet_status.append({
                "type": "waste",
                "title": "Backdate bouquet assembly",
                "name": bouquet.get("name"),
                "age_hours": round(age_hours, 1),
                "priority": 1,
            })

    pending_assembly = [b for b in bouquets
                        if _parse_date(b.get("assembled_at")) is None]

    pending_deliveries = [d for d in deliveries
                          if _parse_date(d.get("arrived_at")) is None]

    if bouquet_status:
        worst = sorted(bouquet_status, key=lambda x: x["priority"])
        worst = sorted(worst, key=lambda x: x["age_hours"], reverse=True)
        return {
            "action": "waste_or_backdate",
            "priority": worst[0]["priority"],
            "title": worst[0]["title"],
            "name": worst[0]["name"],
            "age_hours": worst[0]["age_hours"],
            "fresh_threshold_hours": fresh_threshold_hours,
        }

    if pending_assembly:
        return {
            "action": "assemble",
            "priority": 2,
            "title": "Assemble pending bouquet",
            "name": pending_assembly[0].get("name"),
            "pending_count": len(pending_assembly),
        }

    if pending_deliveries:
        return {
            "action": "receive_delivery",
            "priority": 3,
            "title": "Receive pending delivery",
            "pending_count": len(pending_deliveries),
        }

    return {
        "action": "none",
        "priority": 0,
        "title": "No urgent actions; shop state is healthy",
    }

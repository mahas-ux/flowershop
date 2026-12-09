# === Stage 30: Серии по дням ===
# Project: FlowerShop
from datetime import date, timedelta


def calculate_series_of_actions(bouquets, start_date, end_date):
    """Calculate a series of consecutive days with actions over bouquets.

    Each bouquet that is fresh on a given day contributes a daily action.
    A bouquet is considered fresh if its build date plus its vase life
    is greater than or equal to the current day.
    """
    series = []
    current = start_date
    while current <= end_date:
        day_actions = []
        for bouquet in bouquets:
            if bouquet.is_fresh(current):
                day_actions.append(bouquet.build_date)
        series.append({
            "date": current,
            "actions": day_actions,
        })
        current += timedelta(days=1)
    return series


def summarize_series(series):
    """Summarize a series of daily actions.

    Returns a dictionary with the total number of days covered, the number
    of days with at least one action, and the total number of actions.
    """
    total_days = len(series)
    active_days = sum(1 for entry in series if entry["actions"])
    total_actions = sum(len(entry["actions"]) for entry in series)
    return {
        "total_days": total_days,
        "active_days": active_days,
        "total_actions": total_actions,
    }

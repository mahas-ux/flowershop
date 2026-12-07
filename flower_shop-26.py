# === Stage 26: Недельный отчёт ===
# Project: FlowerShop
from datetime import datetime, timedelta


def build_week_report(bouquets, flowers, report_start):
    """Return a weekly text report about bouquets and flowers.

    report_start is a datetime representing Monday (or any day).
    bouquets: list of dicts with keys name, composition, price, assembled_on.
    flowers: list of dicts with keys name, species, added_on, price.
    """
    start_date = report_start.date()
    end_date = start_date + timedelta(days=6)
    now = datetime.now().date()

    def days_since(date_str):
        day = datetime.strptime(date_str, "%Y-%m-%d").date()
        return (now - day).days

    age = days_since(bouquets[0]["assembled_on"]) if bouquets else 0
    freshness = "fresh" if age <= 7 else "aging" if age <= 14 else "stale"

    total_bouquets = len(bouquets)
    total_flowers = len(flowers)
    total_price = sum(b["price"] for b in bouquets)
    stale_bouquets = [b for b in bouquets if days_since(b["assembled_on"]) > 7]

    lines = []
    lines.append("FLOWER SHOP WEEKLY REPORT")
    lines.append("=========================")
    lines.append(f"Period: {start_date} to {end_date}")
    lines.append(f"Generated: {now}")
    lines.append("")
    lines.append(f"Bouquets: {total_bouquets}")
    lines.append(f"Flowers:  {total_flowers}")
    lines.append(f"Total bouquet value: {total_price:.2f}")
    lines.append("")
    lines.append(f"Bouquet freshness: {freshness}")
    if stale_bouquets:
        lines.append("Stale bouquets (older than 7 days):")
        for b in stale_bouquets:
            lines.append(f"  - {b['name']} ({days_since(b['assembled_on'])} days)")
    lines.append("")
    lines.append("BOUQUETS")
    lines.append("-" * 60)
    header = f"{'Name':<20}{'Composition':<25}{'Price':>10}{'Age(days)':>10}"
    lines.append(header)
    for b in bouquets:
        lines.append(
            f"{b['name']:<20}{b['composition'][:24]:<25}{b['price']:>10.2f}"
            f"{days_since(b['assembled_on']):>10}"
        )
    lines.append("")
    lines.append("FLOWERS")
    lines.append("-" * 60)
    header = f"{'Name':<20}{'Species':<25}{'Added':<10}{'Price':>10}"
    lines.append(header)
    for f in flowers:
        lines.append(
            f"{f['name']:<20}{f['species'][:24]:<25}{f['added_on']:<10}"
            f"{f['price']:>10.2f}"
        )
    return "\n".join(lines)

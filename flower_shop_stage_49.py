# === Stage 49: Табличный вывод ===
# Project: FlowerShop
def render_table(headers, rows):
    """Render a table with aligned columns and truncated values."""
    headers = list(headers)
    rows = [list(r) for r in rows]

    widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(cell))

    def fmt(cells):
        return " | ".join(cell.ljust(widths[i]) for i, cell in enumerate(cells))

    lines = [fmt(headers), "-" * len(fmt(headers))]
    for row in rows:
        truncated = []
        for i, cell in enumerate(row):
            value = str(cell)
            if len(value) > widths[i]:
                value = value[:widths[i] - 3] + "..."
            truncated.append(value)
        lines.append(fmt(truncated))
    return "\n".join(lines)


def format_bouquets(bouquets):
    """Format bouquet records into a readable table."""
    headers = ["Name", "Composition", "Price", "Assembled"]
    rows = []
    for b in bouquets:
        rows.append([b["name"], b["composition"], b["price"], b["assembled"]])
    return render_table(headers, rows)


def format_supplies(supplies):
    """Format supply records into a readable table."""
    headers = ["Flower", "Quantity", "Arrived", "Price per stem"]
    rows = []
    for s in supplies:
        rows.append([s["flower"], s["quantity"], s["arrived"], s["price_per_stem"]])
    return render_table(headers, rows)


def format_waste(wastes):
    """Format waste records into a readable table."""
    headers = ["Flower", "Quantity", "Date", "Reason"]
    rows = []
    for w in wastes:
        rows.append([w["flower"], w["quantity"], w["date"], w["reason"]])
    return render_table(headers, rows)


def print_report(title, body):
    """Print a report title and a formatted table body."""
    print(title)
    print("-" * len(title))
    print(body)
    print()


def console_report(bouquets, supplies, wastes):
    """Print a full shop report to the console."""
    print_report("Flower Shop Report", format_bouquets(bouquets))
    print_report("Supplies", format_supplies(supplies))
    print_report("Waste", format_waste(wastes))

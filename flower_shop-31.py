# === Stage 31: Текстовая гистограмма ===
# Project: FlowerShop
def build_price_histogram(bouquets, block="█", space=" "):
    """Render a text histogram of bouquet price distribution."""
    if not bouquets:
        return "No bouquets to display."

    prices = [bouquet.price for bouquet in bouquets]
    minimum = min(prices)
    maximum = max(prices)
    span = maximum - minimum
    if span == 0:
        span = 1

    buckets = {}
    for price in prices:
        index = int((price - minimum) / span * 9)
        index = max(0, min(8, index))
        buckets[index] = buckets.get(index, 0) + 1

    width = max(buckets.values()) if buckets else 0
    lines = ["Price Distribution Histogram"]
    lines.append("")
    for index in range(9):
        count = buckets.get(index, 0)
        bar = block * count
        label = " " * (width - count) if count else " " * width
        lines.append(f"{minimum + index * span:>6} | {bar}{label}")
    lines.append("")
    lines.append(f"Range: {minimum} - {maximum}")
    lines.append(f"Total bouquets: {len(prices)}")
    return "\n".join(lines)

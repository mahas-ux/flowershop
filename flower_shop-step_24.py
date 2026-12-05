# === Stage 24: Просмотр истории ===
# Project: FlowerShop
from datetime import datetime


def compact_bouquet_view(bouquet):
    """Return a compact one-line representation of a bouquet record.

    Shows id, name, composition summary, price and assembly date.
    """
    bouquet_id = bouquet.get("id")
    name = bouquet.get("name", "Untitled")
    composition = bouquet.get("composition", [])
    price = bouquet.get("price", 0)
    assembly_date = bouquet.get("assembled_at")

    composition_text = _format_composition(composition)
    date_text = _format_date(assembly_date)

    return (
        f"[#{bouquet_id}] {name} "
        f"({composition_text}) "
        f"${price} "
        f"assembled {date_text}"
    )


def _format_composition(composition):
    """Summarize the bouquet composition in a compact way.

    If the composition is empty we show a dash, otherwise we list the
    flowers separated by commas.
    """
    if not composition:
        return "-"
    return ", ".join(str(flower) for flower in composition)


def _format_date(assembly_date):
    """Format the assembly date for compact display.

    Accepts a datetime object or a pre-formatted string and returns a
    short, human-readable date.
    """
    if assembly_date is None:
        return "unknown"

    if isinstance(assembly_date, str):
        return assembly_date

    try:
        return assembly_date.strftime("%Y-%m-%d")
    except (AttributeError, ValueError):
        return str(assembly_date)


def format_bouquet_history(bouquet, max_lines=1):
    """Render a compact history view of a single bouquet record.

    Repeats the compact view for the requested number of lines to
    simulate a scrolling history feed.
    """
    history_lines = []
    for index in range(max_lines):
        history_lines.append(compact_bouquet_view(bouquet))
    return "\n".join(history_lines)


if __name__ == "__main__":
    sample_bouquet = {
        "id": 101,
        "name": "Spring Breeze",
        "composition": ["rose", "tulip", "daisy"],
        "price": 49.99,
        "assembled_at": datetime(2024, 5, 12),
    }

    print(format_bouquet_history(sample_bouquet))

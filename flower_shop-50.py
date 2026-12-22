# === Stage 50: Карточка записи ===
# Project: FlowerShop
def render_bouquet_card(bouquet):
    name = bouquet.get("name", "Untitled")
    assembled = bouquet.get("assembled", "?")
    price = bouquet.get("price", 0)
    flowers = bouquet.get("flowers", [])

    lines = [
        "┌─────────────────────────────┐",
        f"│ {name}                       │",
        "├─────────────────────────────┤",
        f"│ assembled: {assembled}       │",
        f"│ price:     {price:.2f}        │",
        "├─────────────────────────────┤",
        "│ flowers                     │",
        "├─┬────────────────────────────┤",
    ]

    for i, flower in enumerate(flowers, start=1):
        kind = flower.get("kind", "?")
        qty = flower.get("qty", "?")
        fresh = flower.get("fresh", "?")
        lines.append(f"│{i}│ {kind} × {qty} [{fresh}]")

    lines += [
        "└─┴────────────────────────────┘",
        "└─────────────────────────────┘",
    ]
    return "\n".join(lines)


def build_bouquet_card(bouquet):
    return {
        "name": bouquet.get("name", "Untitled"),
        "assembled": bouquet.get("assembled", "?"),
        "price": bouquet.get("price", 0),
        "flowers": bouquet.get("flowers", []),
        "render": render_bouquet_card(bouquet),
    }

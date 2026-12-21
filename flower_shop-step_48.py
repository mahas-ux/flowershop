# === Stage 48: HTML-отчёт ===
# Project: FlowerShop
from html import escape


def render_report(bouquets):
    if not bouquets:
        return "<html><head><title>FlowerShop Report</title></head>" \
               "<body><h1>FlowerShop Report</h1><p>No bouquets available.</p></body></html>"

    lines = [
        "<html>",
        "<head>",
        "<title>FlowerShop Report</title>",
        "</head>",
        "<body>",
        "<h1>FlowerShop Report</h1>",
        "<table border='1' cellpadding='5'>",
        "<tr><th>Name</th><th>Composition</th><th>Price</th><th>Assembly Date</th></tr>",
    ]

    for bouquet in bouquets:
        name = escape(str(getattr(bouquet, "name", "")))
        composition = escape(str(getattr(bouquet, "composition", "")))
        price = escape(str(getattr(bouquet, "price", "")))
        assembly_date = escape(str(getattr(bouquet, "assembly_date", "")))
        lines.append(
            "<tr><td>{0}</td><td>{1}</td><td>{2}</td><td>{3}</td></tr>".format(
                name, composition, price, assembly_date
            )
        )

    lines += [
        "</table>",
        "</body>",
        "</html>",
    ]

    return "\n".join(lines)

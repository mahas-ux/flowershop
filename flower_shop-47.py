# === Stage 47: Отчёт в Markdown ===
# Project: FlowerShop
def render_markdown_report(title: str, rows: list[tuple[str, str]]) -> str:
    """Render a report as a Markdown table."""
    if not rows:
        return f"# {title}\n\nThere is no data to display.\n"
    headers = [column for column, _ in rows[0]]
    table = [f"| {' | '.join(headers)} |",
             f"| {'--- |' * len(headers)} |"]
    for row in rows:
        table.append(f"| {' | '.join(str(value) for value in row)} |")
    return f"# {title}\n\n" + "\n".join(table) + "\n"


def export_report_to_markdown(report_title: str, report_rows: list[tuple[str, str]]) -> str:
    """Export a report to Markdown and return the rendered document."""
    return render_markdown_report(report_title, report_rows)


def save_report_to_file(path: str, report_title: str, report_rows: list[tuple[str, str]]) -> None:
    """Export a report to Markdown and save it to a file."""
    document = export_report_to_markdown(report_title, report_rows)
    with open(path, "w", encoding="utf-8") as report_file:
        report_file.write(document)


if __name__ == "__main__":
    sample_rows = [
        ("Bouquet", "Price"),
        ("Rose", "5.00"),
        ("Tulip", "3.50"),
        ("Sunflower", "4.25"),
    ]
    print(export_report_to_markdown("Flower Shop Report", sample_rows))

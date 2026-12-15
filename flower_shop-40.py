# === Stage 40: Экспорт в CSV ===
# Project: FlowerShop
import csv
import io


def bouquet_to_csv_row(bouquet):
    """Serialize a bouquet dictionary into a single CSV-formatted string line.

    Handles field values that may contain commas, quotes, or newlines by
    applying standard CSV quoting and escaping rules.
    """
    writer = csv.writer(io.StringIO(), quoting=csv.QUOTE_MINIMAL)
    writer.writerow([bouquet.get("name", ""), bouquet.get("composition", ""),
                     bouquet.get("price", ""), bouquet.get("assembled_on", "")])
    return writer.getvalue().rstrip("\r\n")


def bouquet_from_csv_line(line):
    """Parse a CSV-formatted string line back into a bouquet dictionary."""
    reader = csv.reader(io.StringIO(line))
    record = next(reader, [])
    return {
        "name": record[0] if len(record) > 0 else "",
        "composition": record[1] if len(record) > 1 else "",
        "price": record[2] if len(record) > 2 else "",
        "assembled_on": record[3] if len(record) > 3 else "",
    }


def export_bouquets_to_csv(bouquets):
    """Export a list of bouquet dictionaries into a full CSV string.

    The header row lists the bouquet field names followed by a newline so
    that multiple bouquets can be written in one pass.
    """
    fieldnames = ["name", "composition", "price", "assembled_on"]
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(fieldnames)
    for bouquet in bouquets:
        writer.writerow([bouquet.get(f, "") for f in fieldnames])
    return buffer.getvalue()


def import_bouquets_from_csv(text):
    """Import bouquets from a CSV string produced by export_bouquets_to_csv."""
    reader = csv.DictReader(io.StringIO(text))
    return [dict(row) for row in reader]

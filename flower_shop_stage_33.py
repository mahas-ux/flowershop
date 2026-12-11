# === Stage 33: Календарная сетка ===
# Project: FlowerShop
from calendar import monthcalendar


def render_flower_calendar(flowers, year, month):
    """Render a month's flowers as a text grid by delivery date."""
    days = monthcalendar(year, month)
    rows = ["  Mon Tue Wed Thu Fri Sat Sun"]
    for week in days:
        cells = []
        for day in week:
            if day == 0:
                cells.append("   ")
            else:
                day_str = str(day).rjust(2)
                flowers_on_day = [f.name for f in flowers if f.delivery_date is not None
                                  and f.delivery_date.month == month
                                  and f.delivery_date.year == year
                                  and f.delivery_date.day == day]
                if flowers_on_day:
                    label = " ".join(flowers_on_day)
                    cells.append(label[:9].ljust(9))
                else:
                    cells.append("   ")
        rows.append(" ".join(cells))
    return "\n".join(rows)


class Flower:
    def __init__(self, name, delivery_date):
        self.name = name
        self.delivery_date = delivery_date

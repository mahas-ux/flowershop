# === Stage 27: Месячный отчёт ===
# Project: FlowerShop
from collections import defaultdict


class MonthlyReport:
    """Builds a monthly summary report and compares it to the previous month."""

    def __init__(self, current_month_orders, previous_month_orders):
        self._current = self._summarize(current_month_orders)
        self._previous = self._summarize(previous_month_orders)

    @staticmethod
    def _summarize(orders):
        revenue = 0.0
        count = 0
        by_flower = defaultdict(float)
        for order in orders:
            revenue += order.total_price
            count += 1
            for flower, price in order.line_items:
                by_flower[flower] += price
        return {
            "revenue": revenue,
            "order_count": count,
            "average_order": revenue / count if count else 0.0,
            "top_flower": max(by_flower.items(), key=lambda item: item[1]),
        }

    def get_revenue_change(self):
        if not self._previous["order_count"]:
            return self._current["revenue"]
        return self._current["revenue"] - self._previous["revenue"]

    def get_revenue_growth_percent(self):
        if not self._previous["revenue"]:
            return 0.0
        return (
            (self._current["revenue"] - self._previous["revenue"])
            / self._previous["revenue"]
            * 100.0
        )

    def get_order_count_change(self):
        return self._current["order_count"] - self._previous["order_count"]

    def get_order_count_growth_percent(self):
        if not self._previous["order_count"]:
            return 0.0
        return (
            (self._current["order_count"] - self._previous["order_count"])
            / self._previous["order_count"]
            * 100.0
        )

    def get_top_flower(self):
        return self._current["top_flower"][0]

    def get_revenue(self):
        return self._current["revenue"]

    def get_average_order(self):
        return self._current["average_order"]


def build_monthly_report(current_orders, previous_orders):
    """Entry point that returns a MonthlyReport for the current vs. previous month."""
    return MonthlyReport(current_orders, previous_orders)


def format_monthly_report(report):
    """Renders a human-readable monthly report string."""
    lines = []
    lines.append("Monthly Report")
    lines.append("==============")
    lines.append(f"Current revenue: {report.get_revenue():.2f}")
    lines.append(f"Current orders:  {report.get_order_count()}")
    lines.append(f"Average order:   {report.get_average_order():.2f}")
    lines.append(f"Top flower:      {report.get_top_flower()}")
    lines.append(f"Revenue change:  {report.get_revenue_change():.2f}")
    lines.append(
        f"Revenue growth:  {report.get_revenue_growth_percent():.1f}%"
    )
    lines.append(f"Orders change:   {report.get_order_count_change()}")
    lines.append(
        f"Orders growth:   {report.get_order_count_growth_percent():.1f}%"
    )
    return "\n".join(lines)


def main():
    current_orders = [
        {"total_price": 100.0, "line_items": [("Rose", 60.0), ("Tulip", 40.0)]},
        {"total_price": 150.0, "line_items": [("Rose", 100.0), ("Lily", 50.0)]},
    ]
    previous_orders = [
        {"total_price": 90.0, "line_items": [("Rose", 50.0), ("Tulip", 40.0)]},
        {"total_price": 80.0, "line_items": [("Lily", 30.0), ("Tulip", 50.0)]},
        {"total_price": 70.0, "line_items": [("Rose", 40.0), ("Sunflower", 30.0)]},
    ]
    report = build_monthly_report(current_orders, previous_orders)
    print(format_monthly_report(report))


if __name__ == "__main__":
    main()

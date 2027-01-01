# === Stage 67: Повторяющиеся напоминания ===
# Project: FlowerShop
"""flower_shop.reminders: recurring reminder schedules and next-date calculation.

Supports daily, weekly, and monthly recurrence. Each reminder stores a human-
readable description and a period, and can compute the next occurrence after a
given anchor date. Only the standard library is used.
"""

from datetime import date, timedelta

DAILY = "daily"
WEEKLY = "weekly"
MONTHLY = "monthly"


def make_reminder(kind, anchor):
    """Create a reminder with a sensible default description."""
    if kind == DAILY:
        return Reminder("daily", anchor, 1)
    if kind == WEEKLY:
        return Reminder("weekly", anchor, 7)
    if kind == MONTHLY:
        return Reminder("monthly", anchor, 30)
    raise ValueError(f"unknown reminder kind: {kind!r}")


class Reminder:
    """A recurring reminder that steps forward by a fixed period."""

    def __init__(self, kind, anchor, period):
        self.kind = kind
        self.anchor = anchor
        self.period = period

    def next_after(self, when):
        """Return the next reminder date strictly after ``when``."""
        return self.step(when + timedelta(days=1))

    def step(self, when):
        """Advance from ``when`` by one period."""
        if self.kind == DAILY:
            return when + timedelta(days=self.period)
        if self.kind == WEEKLY:
            return when + timedelta(weeks=self.period)
        if self.kind == MONTHLY:
            return self.advance_month(when)
        raise ValueError(f"unknown reminder kind: {self.kind!r}")

    def advance_month(self, when):
        """Add ``self.period`` months to ``when`` using dateutil-free math."""
        total_months = when.month - 1 + self.period * 12
        year = total_months // 12
        month = total_months % 12 + 1
        day = min(when.day, calendar.monthrange(year, month)[1])
        return date(year, month, day)

    def description(self):
        """Human-readable description of the recurrence."""
        if self.kind == DAILY:
            return "every " + str(self.period) + " day(s)"
        if self.kind == WEEKLY:
            return "every " + str(self.period) + " week(s)"
        if self.kind == MONTHLY:
            return "every " + str(self.period) + " month(s)"
        raise ValueError(f"unknown reminder kind: {self.kind!r}")

    def __repr__(self):
        return (
            f"Reminder(kind={self.kind!r}, anchor={self.anchor!r}, "
            f"period={self.period})"
        )

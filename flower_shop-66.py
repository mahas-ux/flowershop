# === Stage 66: Напоминания ===
# Project: FlowerShop
"""FlowerShop stage 66: bouquet expiry reminders and overdue listing.

This module is self-contained. It relies only on the standard library and
does not import any other project code. It adds an expiry date to the
Bouquet entity and provides helpers to create and list overdue reminders.
"""

from datetime import date, datetime, timedelta


class Bouquet:
    """A bouquet of flowers assembled on a given date.

    Attributes:
        name: display name of the bouquet.
        composition: list of flower names making up the bouquet.
        price: unit price of the bouquet in the shop currency.
        assembled_on: date the bouquet was assembled.
        expires_on: date the bouquet stays fresh; ``None`` means no limit.
    """

    def __init__(self, name, composition, price, assembled_on, expires_on=None):
        self.name = name
        self.composition = composition
        self.price = price
        self.assembled_on = assembled_on
        self.expires_on = expires_on

    def is_expired(self, today=None):
        """Return ``True`` when the bouquet's shelf life has passed.

        A bouquet with no expiry date is never considered expired.
        """
        if self.expires_on is None:
            return False
        today = today or date.today()
        return today > self.expires_on

    def days_left(self, today=None):
        """Return the number of whole days until expiry.

        Negative values mean the bouquet is already overdue. Bouquets
        without an expiry date return ``None``.
        """
        if self.expires_on is None:
            return None
        today = today or date.today()
        return (self.expires_on - today).days


class BouquetReminder:
    """A reminder attached to a bouquet, flagged when it goes overdue.

    Attributes:
        bouquet: the bouquet this reminder refers to.
        scheduled_date: the date the reminder becomes active.
        overdue: whether the reminder is already past its scheduled date.
        notified: whether the florist has already been warned.
    """

    def __init__(self, bouquet, scheduled_date):
        self.bouquet = bouquet
        self.scheduled_date = scheduled_date
        today = date.today()
        self.overdue = scheduled_date < today
        self.notified = False

    def remind(self):
        """Mark the reminder as sent once so it is not repeated."""
        self.notified = True


def create_expiry_reminders(bouquets, lead_days=0, today=None):
    """Create expiry reminders for bouquets that need a heads-up.

    Args:
        bouquets: iterable of :class:`Bouquet` instances.
        lead_days: how many days before expiry to trigger a reminder.
        today: reference date for calculations, defaults to today.

    Returns:
        A list of :class:`BouquetReminder` objects. Bouquets without an
        expiry date are ignored.
    """
    today = today or date.today()
    reminders = []
    for bouquet in bouquets:
        if bouquet.expires_on is None:
            continue
        trigger = bouquet.expires_on - timedelta(days=lead_days)
        reminders.append(BouquetReminder(bouquet, trigger))
    return reminders


def list_overdue_reminders(reminders, today=None):
    """Return the subset of reminders that are currently overdue.

    Args:
        reminders: iterable of :class:`BouquetReminder` instances.
        today: reference date for calculations, defaults to today.

    Returns:
        A new list containing only the overdue reminders.
    """
    today = today or date.today()
    overdue = []
    for reminder in reminders:
        if reminder.scheduled_date < today:
            overdue.append(reminder)
    return overdue


def notify_overdue(reminders, today=None):
    """Send reminders for all overdue bouquets and return what was sent.

    Args:
        reminders: iterable of :class:`BouquetReminder` instances.
        today: reference date for calculations, defaults to today.

    Returns:
        A list of reminders that were notified.
    """
    today = today or date.today()
    sent = []
    for reminder in reminders:
        if reminder.scheduled_date < today and not reminder.notified:
            reminder.remind()
            sent.append(reminder)
    return sent

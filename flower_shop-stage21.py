# === Stage 21: Статусы записей ===
# Project: FlowerShop
"""
Stage 21/83 - FlowerShop: bouquet lifecycle statuses and allowed transitions.

Defines the lifecycle status model for a bouquet: the set of valid statuses
and the table of permitted transitions between them.
"""

LIFECYCLE_STATUS = "lifecycle_status"

STATUS_CREATED = "created"
STATUS_IN_STOCK = "in_stock"
STATUS_SOLD = "sold"
STATUS_EXPIRED = "expired"
STATUS_WITHDRAWN = "withdrawn"

ALL_STATUSES = [
    STATUS_CREATED,
    STATUS_IN_STOCK,
    STATUS_SOLD,
    STATUS_EXPIRED,
    STATUS_WITHDRAWN,
]

ALLOWED_TRANSITIONS = {
    STATUS_CREATED: [STATUS_IN_STOCK],
    STATUS_IN_STOCK: [STATUS_SOLD, STATUS_EXPIRED],
    STATUS_SOLD: [STATUS_EXPIRED],
    STATUS_EXPIRED: [],
    STATUS_WITHDRAWN: [],
}

DEFAULT_STATUS = STATUS_CREATED


def is_status_valid(status):
    return status in ALL_STATUSES


def is_transition_allowed(from_status, to_status):
    if not is_status_valid(from_status):
        return False
    if not is_status_valid(to_status):
        return False
    return to_status in ALLOWED_TRANSITIONS.get(from_status, [])


def next_statuses(status):
    return list(ALLOWED_TRANSITIONS.get(status, []))

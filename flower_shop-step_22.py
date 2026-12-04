# === Stage 22: Смена статуса ===
# Project: FlowerShop
from datetime import date


class StatusTransitionError(Exception):
    def __init__(self, bouquet_name, current, target):
        self.bouquet_name = bouquet_name
        self.current = current
        self.target = target
        super().__init__(
            f"Cannot change bouquet '{bouquet_name}' from "
            f"'{current}' to '{target}'"
        )


class Bouquet:
    _ALLOWED_TRANSITIONS = {
        "assembled": "sold",
        "sold": "expired",
        "assembled": "expired",
        "assembled": "returned",
        "sold": "returned",
        "expired": "returned",
    }

    def __init__(self, bouquet_id, bouquet_name, flowers, price, assembled_date):
        self.bouquet_id = bouquet_id
        self.bouquet_name = bouquet_name
        self.flowers = flowers
        self.price = price
        self.assembled_date = assembled_date
        self.status = "assembled"
        self.change_history = []

    @property
    def current_status(self):
        return self.status

    def change_status(self, target_status, reason):
        current_status = self.status
        if target_status not in self._ALLOWED_TRANSITIONS.get(current_status, []):
            raise StatusTransitionError(
                self.bouquet_name, current_status, target_status
            )
        self.status = target_status
        self.change_history.append(
            {
                "date": date.today(),
                "from": current_status,
                "to": target_status,
                "reason": reason,
            }
        )
        return self.change_history[-1]

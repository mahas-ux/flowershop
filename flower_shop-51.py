# === Stage 51: Настройки приложения ===
# Project: FlowerShop
DEFAULT_SETTINGS = {
    "currency": "RUB",
    "tax_rate": 0.0,
    "min_viability_days": 7,
    "wilt_tolerance_days": 1,
    "auto_writeoff": True,
    "working_days": ["monday", "tuesday", "wednesday", "thursday", "friday"],
    "max_bouquet_price": 0.0,
    "min_bouquet_price": 0.0,
    "default_packaging": "simple",
    "notifications_enabled": True,
    "allowed_bouquet_names": [],
    "currency_symbols": {"RUB": "₽", "USD": "$", "EUR": "€"},
}

VALID_PACKAGING = {"simple", "premium", "luxury"}
VALID_CURRENCY = {"RUB", "USD", "EUR"}
VALID_DEFAULT_PACKAGING = {"simple", "premium", "luxury"}


def sanitize_working_days(raw):
    days = []
    for item in raw:
        key = str(item).lower()
        if key in {"monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"}:
            days.append(key)
    return sorted(set(days))


def sanitize_currency_symbols(currencies):
    symbols = {}
    for cur in currencies:
        if cur.upper() in VALID_CURRENCY:
            symbols[cur] = str(currencies[cur])
    return symbols


def sanitize_settings(raw):
    settings = dict(DEFAULT_SETTINGS)

    if raw:
        if "currency" in raw:
            currency = str(raw["currency"]).upper()
            if currency not in VALID_CURRENCY:
                raise ValueError("Invalid currency: %s" % raw["currency"])
            settings["currency"] = currency

        if "tax_rate" in raw:
            tax_rate = float(raw["tax_rate"])
            if not 0.0 <= tax_rate <= 1.0:
                raise ValueError("tax_rate must be between 0 and 1")
            settings["tax_rate"] = tax_rate

        if "min_viability_days" in raw:
            days = int(raw["min_viability_days"])
            if days < 0:
                raise ValueError("min_viability_days must not be negative")
            settings["min_viability_days"] = days

        if "wilt_tolerance_days" in raw:
            days = int(raw["wilt_tolerance_days"])
            if days < 0:
                raise ValueError("wilt_tolerance_days must not be negative")
            settings["wilt_tolerance_days"] = days

        if "auto_writeoff" in raw:
            settings["auto_writeoff"] = bool(raw["auto_writeoff"])

        if "working_days" in raw:
            settings["working_days"] = sanitize_working_days(raw["working_days"])

        if "max_bouquet_price" in raw:
            price = float(raw["max_bouquet_price"])
            if price < 0:
                raise ValueError("max_bouquet_price must not be negative")
            settings["max_bouquet_price"] = price

        if "min_bouquet_price" in raw:
            price = float(raw["min_bouquet_price"])
            if price < 0:
                raise ValueError("min_bouquet_price must not be negative")
            settings["min_bouquet_price"] = price

        if "default_packaging" in raw:
            packaging = str(raw["default_packaging"]).lower()
            if packaging not in VALID_DEFAULT_PACKAGING:
                raise ValueError("Invalid default_packaging: %s" % raw["default_packaging"])
            settings["default_packaging"] = packaging

        if "notifications_enabled" in raw:
            settings["notifications_enabled"] = bool(raw["notifications_enabled"])

        if "currency_symbols" in raw:
            settings["currency_symbols"] = sanitize_currency_symbols(raw["currency_symbols"])

        if "allowed_bouquet_names" in raw:
            allowed = []
            for name in raw["allowed_bouquet_names"]:
                allowed.append(str(name))
            settings["allowed_bouquet_names"] = allowed

    return settings


def build_settings(raw=None):
    return sanitize_settings(raw)


if __name__ == "__main__":
    demo_raw = {
        "currency": "usd",
        "tax_rate": 0.1,
        "min_viability_days": 5,
        "working_days": ["Monday", "Wednesday", "Friday"],
        "auto_writeoff": False,
        "default_packaging": "premium",
        "currency_symbols": {"USD": "$", "EUR": "e"},
    }
    result = build_settings(demo_raw)
    print(result)

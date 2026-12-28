# === Stage 60: Алиасы команд ===
# Project: FlowerShop
import random
import datetime


class CommandRegistry:
    """Keeps command aliases and user abbreviations mapped to handler names."""

    def __init__(self):
        self._aliases = {}
        self._abbreviations = {}

    def register(self, name, alias=None, abbreviation=None):
        self._aliases[name] = alias
        self._abbreviations[name] = abbreviation

    def resolve(self, user_input):
        stripped = user_input.strip().lower()
        if stripped in self._aliases:
            return self._aliases[stripped]
        if stripped in self._abbreviations:
            return self._abbreviations[stripped]
        return None


BUILTIN_COMMANDS = {
    "list": ("list", "ls", "l"),
    "add": ("add", "a", "new"),
    "order": ("order", "o", "stock"),
    "fresh": ("fresh", "f", "check"),
    "writeoff": ("writeoff", "w", "drop"),
    "help": ("help", "?", "h"),
}

USER_COMMANDS = {
    "quick": ("quick", "q", "fast"),
    "bloom": ("bloom", "b", "flower"),
}


def build_registry():
    registry = CommandRegistry()
    for name, alias, abbreviation in BUILTIN_COMMANDS.values():
        registry.register(name, alias, abbreviation)
    for name, alias, abbreviation in USER_COMMANDS.values():
        registry.register(name, alias, abbreviation)
    return registry


def normalize_input(user_input):
    cleaned = user_input.strip()
    if not cleaned:
        return ""
    first_word = cleaned.split()[0].lower()
    return first_word


def dispatch(user_input, registry):
    first_word = normalize_input(user_input)
    if not first_word:
        return None
    command_name = registry.resolve(user_input)
    if command_name is None:
        return ("unknown", first_word)
    return ("known", command_name)

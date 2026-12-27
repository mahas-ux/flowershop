# === Stage 58: Подсказки команд ===
# Project: FlowerShop
"""FlowerShop: fuzzy command-name suggestion via difflib.

Provides a small, self-contained suggestion helper that maps a possibly
misspelled command name to the closest known command.
"""

import difflib

SUGGESTION_CUTOFF = 0.4


def suggest_command(query, known_commands):
    """Return the best-known command for *query* or None.

    Uses difflib.SequenceMatcher ratio so that very short names do not
    produce misleading results. The returned value is the first known
    command whose similarity ratio meets the cutoff.
    """
    if not query:
        return None
    if not known_commands:
        return None
    best_match = None
    best_ratio = SUGGESTION_CUTOFF
    for candidate in known_commands:
        ratio = difflib.SequenceMatcher(
            None, query, candidate, autojunk=False
        ).ratio()
        if ratio > best_ratio:
            best_ratio = ratio
            best_match = candidate
    return best_match


def format_suggestion(query, suggestion):
    """Return a friendly hint string or an empty string."""
    if not suggestion:
        return ""
    return f"Did you mean '{suggestion}'?"

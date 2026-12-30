# === Stage 63: Постраничная навигация ===
# Project: FlowerShop
"""Page navigation helper for the FlowerShop console.

Provides a terminal-independent 'next / previous' pager so the
bunch listing can be split across pages regardless of the real
terminal width. This module is self-contained and only depends on
the standard library.
"""

import sys

PAGE_SIZE = 8
MAX_VISIBLE = 50


def clamp(value, low, high):
    """Return value limited to the inclusive [low, high] range."""
    if value < low:
        return low
    if value > high:
        return high
    return value


def page_count(total, size):
    """Number of pages needed to show 'total' rows with 'size' per page."""
    if total <= 0:
        return 0
    return (total + size - 1) // size


def current_page_number(current_index, total_pages):
    """1-based page index for the given 0-based 'current_index'."""
    if current_index < 0:
        return 1
    if total_pages <= 1:
        return 1
    return clamp(current_index // PAGE_SIZE + 1, 1, total_pages)


def slice_rows(items, current_index, total_pages):
    """Return the list of items shown on the page for 'current_index'."""
    if not items:
        return []
    total_pages = page_count(len(items), PAGE_SIZE)
    if total_pages <= 1:
        return items
    page = current_page_number(current_index, total_pages)
    start = (page - 1) * PAGE_SIZE
    end = start + PAGE_SIZE
    return items[start:end]


def render_footer(current_index, total_pages):
    """Human-readable footer describing the current page position."""
    page = current_page_number(current_index, total_pages)
    return f"Page {page} of {total_pages}"


def prompt_page_change(current_index, total_pages):
    """Ask the user which page to jump to and return the new index.

    The function is independent of the real terminal: it works with a
    provided stream so it can be reused in tests. Returns the 0-based
    index of the selected page, or 'current_index' if the user does
    not choose a valid page.
    """
    page = current_page_number(current_index, total_pages)
    if total_pages <= 1:
        return current_index
    prompt = f"{render_footer(current_index, total_pages)} "
    try:
        raw = input(prompt)
    except EOFError:
        return current_index
    except KeyboardInterrupt:
        return current_index
    try:
        chosen = int(raw.strip())
    except (TypeError, ValueError):
        return current_index
    if chosen < 0:
        return current_index
    if chosen > total_pages:
        return current_index
    return (chosen - 1) * PAGE_SIZE


def render_page_header(items, current_index, total_pages):
    """Optional header printed before a page of items."""
    header = f"=== Page {current_page_number(current_index, total_pages)} " \
             f"of {total_pages} ==="
    return header + "\n" + "\n".join(str(item) for item in items)


def next_page_index(current_index, total_pages):
    """Return the 0-based index of the next page, or current_index."""
    if total_pages <= 1:
        return current_index
    page = current_page_number(current_index, total_pages)
    if page >= total_pages:
        return current_index
    return page * PAGE_SIZE


def previous_page_index(current_index, total_pages):
    """Return the 0-based index of the previous page, or current_index."""
    if total_pages <= 1:
        return current_index
    page = current_page_number(current_index, total_pages)
    if page <= 1:
        return current_index
    return (page - 2) * PAGE_SIZE


def is_last_page(current_index, total_pages):
    """True when 'current_index' already points at the final page."""
    return total_pages <= 1 or \
        current_page_number(current_index, total_pages) >= total_pages

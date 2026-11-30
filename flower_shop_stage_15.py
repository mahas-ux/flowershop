# === Stage 15: Постраничный вывод ===
# Project: FlowerShop
"""Pagination helper for bouquet list in FlowerShop."""

import math


def page_size_from_length(total: int, default: int = 20) -> int:
    """Return a page size derived from the total number of bouquets.

    Falls back to a sane default for empty or tiny collections so the
    pagination loop always has a usable chunk size.
    """
    if total <= 0:
        return default
    return max(1, min(default, total))


def page_number_from_offset(offset: int, size: int) -> int:
    """Convert a zero-based offset into a one-based page number."""
    if size <= 0:
        return 1
    return (offset // size) + 1


def total_pages(length: int, size: int) -> int:
    """Number of pages needed to hold ``length`` items at ``size`` each."""
    if size <= 0:
        return 1 if length > 0 else 0
    return math.ceil(length / size)


def iter_page(items, index: int, size: int):
    """Yield a single page (a list slice) of ``items``.

    ``index`` is the one-based page number requested by the user.
    """
    if size <= 0:
        size = len(items) or 1
    if index < 1:
        index = 1
    start = (index - 1) * size
    end = start + size
    return items[start:end]


def paginated_bouquets(bouquets, page: int = 1, size: int = 20):
    """Return ``(bouquets_on_page, total_pages, current_page)``.

    Safe for empty collections: yields an empty page and a zero total.
    """
    total = len(bouquets)
    if total == 0:
        return [], 0, page
    if size <= 0:
        size = page_size_from_length(total)
    if page < 1:
        page = 1
    if page > total_pages(total, size):
        page = total_pages(total, size)
    page_items = iter_page(bouquets, page, size)
    return page_items, total_pages(total, size), page

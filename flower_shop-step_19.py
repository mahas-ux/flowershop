# === Stage 19: Массовое обновление ===
# Project: FlowerShop
def batch_update_bouquets(bouquets, predicate, field, new_value):
    """Preview and apply a mass update to selected bouquets.

    predicate: callable(bouquet) -> bool, selects which bouquets to update.
    field:     name of the attribute to change.
    new_value: value assigned to the selected bouquets.
    """
    selected = [b for b in bouquets if predicate(b)]

    if not selected:
        print("No bouquets selected for update.")
        return []

    changes = []
    for bouquet in selected:
        before = getattr(bouquet, field)
        setattr(bouquet, field, new_value)
        changes.append((id(bouquet), bouquet.name, before, new_value))

    print(f"Updated {len(changes)} bouquet(s):")
    for bouquet_id, name, before, after in changes:
        print(f"  [{bouquet_id}] {name}: {field} {before!r} -> {after!r}")

    return changes


def preview_batch_update(bouquets, predicate, field, new_value):
    """Show the changes a batch update would make without applying them."""
    selected = [b for b in bouquets if predicate(b)]

    if not selected:
        print("No bouquets would be updated.")
        return []

    print(f"Would update {len(selected)} bouquet(s):")
    for bouquet in selected:
        before = getattr(bouquet, field)
        print(f"  {bouquet.name}: {field} {before!r} -> {new_value!r}")

    return selected


if __name__ == "__main__":
    class Bouquet:
        def __init__(self, name, composition, price, assembled_on):
            self.name = name
            self.composition = composition
            self.price = price
            self.assembled_on = assembled_on

    sample = [
        Bouquet("Spring", ["rose", "tulip"], 1200, "2024-05-01"),
        Bouquet("Summer", ["sunflower", "iris"], 1500, "2024-06-15"),
        Bouquet("Autumn", ["marigold"], 900, "2024-09-10"),
    ]

    preview_batch_update(sample, lambda b: b.price < 1200, "price", 950)
    batch_update_bouquets(
        sample, lambda b: b.price < 1200, "price", 950
    )

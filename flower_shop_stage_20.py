# === Stage 20: Избранное ===
# Project: FlowerShop
import datetime


class Bouquet:
    def __init__(self, name, composition, price, assembled_on):
        self.name = name
        self.composition = composition
        self.price = price
        self.assembled_on = assembled_on
        self.is_favorite = False

    def mark_favorite(self):
        self.is_favorite = True

    def unmark_favorite(self):
        self.is_favorite = False

    def is_favorited(self):
        return self.is_favorite


def collect_favorites(bouquets):
    favorites = []
    for bouquet in bouquets:
        if bouquet.is_favorited():
            favorites.append(bouquet)
    return favorites


def toggle_favorite(bouquet):
    if bouquet.is_favorited():
        bouquet.unmark_favorite()
    else:
        bouquet.mark_favorite()
    return bouquet


def print_favorite_list(bouquets):
    favorites = collect_favorites(bouquets)
    if len(favorites) == 0:
        print("No favorite bouquets.")
        return
    print("Favorite bouquets:")
    for bouquet in favorites:
        print(f"  - {bouquet.name} ({bouquet.price} RUB)")


if __name__ == "__main__":
    sample = [
        Bouquet("Spring", ["rose", "tulip"], 1200.0, datetime.date(2025, 1, 1)),
        Bouquet("Summer", ["sunflower"], 900.0, datetime.date(2025, 6, 1)),
    ]
    toggle_favorite(sample[0])
    toggle_favorite(sample[1])
    sample[0].unmark_favorite()
    print_favorite_list(sample)

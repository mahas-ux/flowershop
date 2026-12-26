# === Stage 56: Подкоманды изменения ===
# Project: FlowerShop
import argparse
from datetime import date, timedelta


def cmd_edit(args):
    bouquet = find_bouquet(args.shop, args.id)
    if not bouquet:
        print(f"Bouquet {args.id} not found.")
        return
    bouquet.name = args.name
    bouquet.price = float(args.price)
    bouquet.assembled_on = args.assembled_on
    print(f"Bouquet {args.id} edited: {bouquet.name} at {bouquet.price}.")


def cmd_delete(args):
    bouquet = find_bouquet(args.shop, args.id)
    if not bouquet:
        print(f"Bouquet {args.id} not found.")
        return
    bouquet.assembled_on = None
    print(f"Bouquet {args.id} deleted.")


def cmd_report(args):
    bouquet = find_bouquet(args.shop, args.id)
    if not bouquet:
        print(f"Bouquet {args.id} not found.")
        return
    freshness = freshness_days(bouquet.assembled_on, args.now)
    status = "fresh" if freshness >= 0 else "wilted"
    print(f"Bouquet {args.id}: {bouquet.name}, {bouquet.price}, "
          f"freshness={freshness}d, status={status}")


def find_bouquet(shop, bouquet_id):
    for bouquet in shop.bouquets:
        if bouquet.id == bouquet_id:
            return bouquet
    return None


def freshness_days(assembled_on, now):
    if assembled_on is None:
        return None
    return (now - assembled_on).days

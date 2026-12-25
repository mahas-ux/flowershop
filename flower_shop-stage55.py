# === Stage 55: Подкоманды argparse ===
# Project: FlowerShop
import argparse
import json
import sys
from datetime import datetime


def load_bouquets(path):
    if not path or not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_bouquets(path, bouquets):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(bouquets, file, ensure_ascii=False, indent=2)


def add_bouquet(bouquets, args):
    bouquet = {
        "id": args.id,
        "name": args.name,
        "composition": args.composition,
        "price": float(args.price),
        "assembled_at": args.assembled_at,
    }
    bouquets.append(bouquet)
    save_bouquets(args.path, bouquets)
    print(f"Added bouquet #{bouquet['id']}: {bouquet['name']}")


def list_bouquets(bouquets):
    if not bouquets:
        print("No bouquets found.")
        return
    for bouquet in bouquets:
        print(f"#{bouquet['id']}: {bouquet['name']} "
              f"({bouquet['composition']}, {bouquet['price']} u.e.)")


def show_bouquet(bouquets, bouquet_id):
    for bouquet in bouquets:
        if bouquet["id"] == bouquet_id:
            print(json.dumps(bouquet, ensure_ascii=False, indent=2))
            return
    print(f"Bouquet #{bouquet_id} not found.")


def build_parser():
    parser = argparse.ArgumentParser(
        prog="bouquet",
        description="Manage flower shop bouquets.")
    parser.add_argument("--path", default="bouquets.json")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="Add a new bouquet")
    add.add_argument("--id", type=int, required=True)
    add.add_argument("--name", required=True)
    add.add_argument("--composition", required=True)
    add.add_argument("--price", type=float, required=True)
    add.add_argument("--assembled-at", dest="assembled_at", required=True)
    add.set_defaults(func=add_bouquet)

    sub.add_parser("list", help="List all bouquets")
    sub.add_parser("show", help="Show a bouquet by id")
    show = sub.add_parser("show", help="Show a bouquet by id")
    show.add_argument("--id", type=int, required=True)
    show.set_defaults(func=show_bouquet)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    bouquets = load_bouquets(args.path)
    args.func(bouquets, args)


if __name__ == "__main__":
    main()

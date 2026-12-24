# === Stage 54: Интерактивное меню ===
# Project: FlowerShop
# Menu commands for bouquet management in FlowerShop.
# Commands are stored in a dictionary keyed by user input.
# Uses only the standard library.

from datetime import date, timedelta

# Bouquet data: id -> dict with name, flowers, price, assembly_date.
bouquets = {}
next_bouquet_id = 1

# List of commands available in the interactive menu.
COMMANDS = {
    "add": "Add a new bouquet",
    "list": "List all bouquets",
    "show": "Show bouquet by id",
    "update": "Update bouquet details",
    "delete": "Delete bouquet by id",
    "quit": "Quit the bouquet menu",
}

# Flowers currently in stock: name -> quantity.
stock = {}


def get_bouquet_by_id(bouquet_id):
    """Return bouquet dict for the given id or None."""
    for bouquet in bouquets.values():
        if bouquet["id"] == bouquet_id:
            return bouquet
    return None


def add_bouquet(name, flowers, price):
    """Create a new bouquet and store it in the registry."""
    bouquet_id = next_bouquet_id
    next_bouquet_id += 1
    bouquet = {
        "id": bouquet_id,
        "name": name,
        "flowers": flowers,
        "price": price,
        "assembly_date": date.today(),
    }
    bouquets[bouquet_id] = bouquet
    print(f"Bouquet #{bouquet_id} added.")


def list_bouquets():
    """Print all bouquets in the registry."""
    if not bouquets:
        print("No bouquets found.")
        return
    for bouquet in bouquets.values():
        print(
            f"#{bouquet['id']} {bouquet['name']} "
            f"{bouquet['flowers']} {bouquet['price']} "
            f"{bouquet['assembly_date']}"
        )


def show_bouquet(bouquet_id):
    """Display details of a single bouquet."""
    bouquet = get_bouquet_by_id(bouquet_id)
    if bouquet is None:
        print(f"Bouquet #{bouquet_id} not found.")
        return
    print(
        f"#{bouquet['id']} {bouquet['name']} "
        f"{bouquet['flowers']} {bouquet['price']} "
        f"{bouquet['assembly_date']}"
    )


def update_bouquet(bouquet_id, field, value):
    """Update a single field of an existing bouquet."""
    bouquet = get_bouquet_by_id(bouquet_id)
    if bouquet is None:
        print(f"Bouquet #{bouquet_id} not found.")
        return
    bouquet[field] = value
    print(f"Bouquet #{bouquet_id} updated.")


def delete_bouquet(bouquet_id):
    """Remove a bouquet from the registry by id."""
    bouquet = get_bouquet_by_id(bouquet_id)
    if bouquet is None:
        print(f"Bouquet #{bouquet_id} not found.")
        return
    del bouquets[bouquet_id]
    print(f"Bouquet #{bouquet_id} deleted.")


def run_bouquet_menu():
    """Run the interactive bouquet menu loop."""
    print("Bouquet menu commands:")
    for command, description in COMMANDS.items():
        print(f"  {command}: {description}")
    while True:
        raw = input("Enter command: ").strip().lower()
        command = COMMANDS.get(raw)
        if command is None:
            print("Unknown command. Try again.")
            continue
        if raw == "quit":
            print("Goodbye.")
            break
        elif raw == "add":
            name = input("Bouquet name: ").strip()
            flowers = input("Flowers (comma-separated): ").strip()
            flowers = [f.strip() for f in flowers.split(",")]
            price = float(input("Price: ").strip())
            add_bouquet(name, flowers, price)
        elif raw == "list":
            list_bouquets()
        elif raw == "show":
            bouquet_id = int(input("Bouquet id: ").strip())
            show_bouquet(bouquet_id)
        elif raw == "update":
            bouquet_id = int(input("Bouquet id: ").strip())
            field = input("Field (name, flowers, price): ").strip()
            if field == "price":
                value = float(input("New price: ").strip())
            else:
                value = input("New value: ").strip()
            update_bouquet(bouquet_id, field, value)
        elif raw == "delete":
            bouquet_id = int(input("Bouquet id: ").strip())
            delete_bouquet(bouquet_id)

# === Stage 62: Пошаговый ввод ===
# Project: FlowerShop
import datetime
import re


def _is_valid_date(value):
    try:
        datetime.datetime.strptime(value, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def _parse_date(raw):
    value = raw.strip()
    if not _is_valid_date(value):
        raise ValueError(f"Invalid date '{value}'. Use YYYY-MM-DD.")
    return value


def _prompt_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty. Try again.")


def _prompt_positive_number(prompt):
    while True:
        raw = input(prompt).strip()
        if not re.fullmatch(r"\d+(\.\d+)?", raw):
            print("Enter a positive number, e.g. 199.50.")
            continue
        number = float(raw)
        if number <= 0:
            print("Value must be greater than zero. Try again.")
            continue
        return number


def _prompt_list(prompt, allowed):
    while True:
        value = input(prompt).strip()
        if value in allowed:
            return value
        print(f"Choose one of: {', '.join(allowed)}.")


def prompt_new_bouquet():
    name = _prompt_non_empty("Bouquet name: ")
    flowers = []
    while True:
        flower = _prompt_list("Flower (rose, tulip, sunflower, carnation): ",
                               ["rose", "tulip", "sunflower", "carnation"])
        flowers.append(flower)
        again = input("Add another flower? (y/n): ").strip().lower()
        if again not in ("y", "n"):
            print("Answer 'y' or 'n'.")
            again = input("Add another flower? (y/n): ").strip().lower()
        if again == "n":
            break

    while True:
        price = _prompt_positive_number("Price (rub): ")
        assembly_date_raw = _prompt_non_empty("Assembly date (YYYY-MM-DD): ")
        assembly_date = _parse_date(assembly_date_raw)

        try:
            return {
                "name": name,
                "flowers": flowers,
                "price": price,
                "assembly_date": assembly_date,
            }
        except ValueError as error:
            print(f"Error: {error}")

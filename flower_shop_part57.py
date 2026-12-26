# === Stage 57: Режим dry-run ===
# Project: FlowerShop
import argparse
import datetime


def build_arg_parser():
    parser = argparse.ArgumentParser(
        description="FlowerShop: bouquets, deliveries, freshness and write-offs"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="describe what a mutating operation would change without applying it",
    )
    return parser


def parse_args(argv=None):
    return build_arg_parser().parse_args(argv)


def dry_run_note(operation, message):
    return f"[dry-run] {operation}: {message}"


def describe_bouquet_change(bouquet, field, old_value, new_value):
    return dry_run_note(
        f"bouquet {bouquet.name}",
        f"{field}: {old_value} -> {new_value}",
    )


def describe_deliveries_change(delivery, old_count, new_count):
    return dry_run_note(
        f"delivery {delivery.id}",
        f"stock {old_count} -> {new_count}",
    )


def describe_writeoff_change(writeoff, bouquet, old_count, new_count):
    return dry_run_note(
        f"write-off {writeoff.id}",
        f"bouquet {bouquet.name} stock {old_count} -> {new_count}",
    )


def describe_expiration_change(expired, bouquet, old_date, new_date):
    return dry_run_note(
        f"expiration {expired.id}",
        f"bouquet {bouquet.name} {old_date} -> {new_date}",
    )


def print_dry_run(changes):
    for change in changes:
        print(change)
    print(f"[dry-run] no changes applied; {len(changes)} change(s) shown")


def collect_changes(operation, action):
    changes = []
    for change in action(operation):
        if isinstance(change, str):
            changes.append(change)
    return changes


def run_operation_in_dry_run(operation, action):
    changes = collect_changes(operation, action)
    if changes:
        print_dry_run(changes)
    else:
        print(f"[dry-run] {operation}: nothing would change")


def main(argv=None):
    args = parse_args(argv)
    if args.dry_run:
        print("dry-run mode enabled: mutating operations will only be described")
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

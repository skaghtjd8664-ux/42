import sys


def parse_inventory(args: list[str]) -> dict[str, int]:
    inventory: dict[str, int] = {}
    for arg in args:
        try:
            name, quantity = arg.split(":")
        except ValueError:
            print(f"Error - invalid parameter '{arg}'")
            continue
        if name == "":
            print(f"Error - invalid parameter '{arg}'")
            continue
        if name in inventory:
            print(f"Redundant item '{name}' - discarding")
            continue
        try:
            inventory.update({name: int(quantity)})
        except ValueError as err:
            print(f"Quantity error for '{name}': {err}")
    return inventory


def analyze(inventory: dict[str, int]) -> None:
    """Show items, totals, percentages and the most/least abundant item.

    On a tie, the item that came first on the command line wins, since
    dictionaries keep insertion order and only strict comparisons are used.
    """
    items: list[str] = list(inventory.keys())
    print(f"Item list: {items}")
    total: int = sum(inventory.values())
    print(f"Total quantity of the {len(items)} items: {total}")
    if total != 0:
        for name in items:
            percent: float = round(inventory[name] / total * 100, 1)
            print(f"Item {name} represents {percent}%")
    most: str = items[0]
    least: str = items[0]
    for name in items:
        if inventory[name] > inventory[most]:
            most = name
        if inventory[name] < inventory[least]:
            least = name
    print(f"Item most abundant: {most} with quantity {inventory[most]}")
    print(f"Item least abundant: {least} with quantity {inventory[least]}")


def main() -> None:
    """Parse the inventory, analyze it, then add a new item."""
    print("=== Inventory System Analysis ===")
    inventory: dict[str, int] = parse_inventory(sys.argv[1:])
    print(f"Got inventory: {inventory}")
    if len(inventory) == 0:
        print("Inventory is empty, nothing to analyze.")
    else:
        analyze(inventory)
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()

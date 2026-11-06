import random

ACHIEVEMENTS: list[str] = [
    "First Steps", "Boss Slayer", "Master Explorer", "Collector Supreme",
    "Untouchable", "World Savior", "Crafting Genius", "Strategist",
    "Unstoppable", "Speed Runner", "Survivor", "Treasure Hunter",
    "Sharp Mind", "Hidden Path Finder", "Night Owl", "Lucky Charm",
]


def gen_player_achievements() -> set[str]:
    count: int = random.randint(6, 10)
    return set(random.sample(ACHIEVEMENTS, count))


def main() -> None:
    print("=== Achievement Tracker System ===")
    print()
    names: list[str] = ["Alice", "Bob", "Charlie", "Dylan"]
    players: list[tuple[str, set[str]]] = []
    for name in names:
        players.append((name, gen_player_achievements()))
    for name, achievements in players:
        print(f"Player {name}: {achievements}")
    print()

    all_distinct: set[str] = set()
    common: set[str] = players[0][1]
    for _, achievements in players:
        all_distinct = all_distinct.union(achievements)
        common = common.intersection(achievements)
    print(f"All distinct achievements: {all_distinct}")
    print()
    print(f"Common achievements: {common}")
    print()

    for name, achievements in players:
        others: set[str] = set()
        for other_name, other_achievements in players:
            if other_name != name:
                others = others.union(other_achievements)
        print(f"Only {name} has: {achievements.difference(others)}")
    print()

    catalog: set[str] = set(ACHIEVEMENTS)
    for name, achievements in players:
        print(f"{name} is missing: {catalog.difference(achievements)}")


if __name__ == "__main__":
    main()

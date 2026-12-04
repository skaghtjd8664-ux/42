"""Run tournaments where every creature fights with its own strategy."""

from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory
from ex4 import (AggressiveStrategy, BattleStrategy, InvalidStrategyError,
                 NormalStrategy)


def battle(opponents: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    """Make each opponent face every other one once.

    The tournament never checks which family a creature belongs to:
    it only calls the strategy paired with it, and aborts when that
    strategy refuses the creature.
    """
    fighters = [(factory.create_base(), strategy)
                for factory, strategy in opponents]
    print(" [ " + ", ".join(f"({creature.name}+{strategy.name})"
                            for creature, strategy in fighters) + " ]")
    print("*** Tournament ***")
    print(f"{len(fighters)} opponents involved")
    try:
        for i, (first, first_strategy) in enumerate(fighters):
            for second, second_strategy in fighters[i + 1:]:
                print()
                print("* Battle *")
                print(first.describe())
                print(" vs.")
                print(second.describe())
                print(" now fight!")
                for creature, strategy in ((first, first_strategy),
                                           (second, second_strategy)):
                    for line in strategy.act(creature):
                        print(line)
    except InvalidStrategyError as error:
        print(f"Battle error, aborting tournament: {error}")


def main() -> None:
    """Entry point."""
    flame = FlameFactory()
    transform = TransformCreatureFactory()
    normal = NormalStrategy()
    aggressive = AggressiveStrategy()

    print("Tournament 0 (basic)")
    battle([(flame, normal), (transform, aggressive)])

    print()
    print("Tournament 1 (error)")
    battle([(transform, aggressive), (flame, aggressive)])

    print()
    print("Tournament 2 (multiple)")
    battle([(flame, normal), (transform, aggressive), (transform, normal)])


if __name__ == "__main__":
    main()

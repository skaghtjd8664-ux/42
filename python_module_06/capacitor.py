"""Exercise the transform capability of the ex3 creatures."""

from ex3 import TransformCreatureFactory


def main() -> None:
    """Create the transform factory, then its base and evolved creature.

    For each one: describe, attack, transform, attack again, revert.
    """
    factory = TransformCreatureFactory()
    print("Testing Creature with transform capability")

    print(" base:")
    base = factory.create_base()
    print(base.describe())
    print(base.attack())
    print(base.transform())
    print(base.attack())
    print(base.revert())

    print(" evolved:")
    evolved = factory.create_evolved()
    print(evolved.describe())
    print(evolved.attack())
    print(evolved.transform())
    print(evolved.attack())
    print(evolved.revert())


if __name__ == "__main__":
    main()

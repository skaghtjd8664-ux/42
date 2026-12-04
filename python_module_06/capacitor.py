"""Exercise the transform capability of the ex3 creatures."""

from ex3 import CreatureFactory, TransformCreatureFactory
from ex3.capability import TransformCapability


def test_capability(factory: CreatureFactory) -> None:
    """Describe, attack, transform, attack again and revert each form."""
    print("Testing Creature with transform capability")
    forms = [(" base:", factory.create_base()),
             (" evolved:", factory.create_evolved())]
    for label, creature in forms:
        print(label)
        print(creature.describe())
        print(creature.attack())
        if not isinstance(creature, TransformCapability):
            print(f"{creature.name} has no transform capability.")
            continue
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())


def main() -> None:
    """Entry point."""
    test_capability(TransformCreatureFactory())


if __name__ == "__main__":
    main()

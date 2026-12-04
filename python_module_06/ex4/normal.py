"""The plain strategy: any creature can simply attack."""

from ex3.creature import Creature

from .strategy import BattleStrategy


class NormalStrategy(BattleStrategy):
    """Suitable for any creature: it just attacks."""

    name: str = "Normal"

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, Creature)

    def act(self, creature: Creature) -> list[str]:
        if not self.is_valid(creature):
            raise self.invalid(creature)
        return [creature.attack()]

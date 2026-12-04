"""The capability-aware strategy: transform, attack, then revert."""

from ex3.capability import TransformCapability
from ex3.creature import Creature

from .strategy import BattleStrategy, InvalidStrategyError


class AggressiveStrategy(BattleStrategy):
    """Suitable only for creatures with the transform capability."""

    name: str = "Aggressive"

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> list[str]:
        # Same test as is_valid, written inline so that mypy narrows
        # creature to a TransformCapability for the calls below.
        if not isinstance(creature, TransformCapability):
            raise InvalidStrategyError(
                f"Invalid Creature '{creature.name}' for this "
                "aggressive strategy")
        return [creature.transform(), creature.attack(), creature.revert()]

"""The abstract battle strategy and its dedicated exception."""

from abc import ABC, abstractmethod

from ex3.creature import Creature


class InvalidStrategyError(Exception):
    """Raised when a strategy is applied to a creature it cannot drive."""


class BattleStrategy(ABC):
    """Decides how a creature behaves during a battle."""

    name: str = "abstract"

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        """Tell whether the creature is suitable for this strategy."""

    @abstractmethod
    def act(self, creature: Creature) -> list[str]:
        """Make the creature fight, returning each action's message."""

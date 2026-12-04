"""Abstract factory: the only way the outside world gets creatures."""

from abc import ABC, abstractmethod

from .creature import Creature
from .flame import Flameling, Pyrodon
from .shapeshifter import Morphagon, Shiftling


class CreatureFactory(ABC):
    """Creates the base and the evolved member of one creature family."""

    @abstractmethod
    def create_base(self) -> Creature:
        """Create the base form of the family."""

    @abstractmethod
    def create_evolved(self) -> Creature:
        """Create the evolved form of the family."""


class FlameFactory(CreatureFactory):
    """Factory of the flame family."""

    def create_base(self) -> Flameling:
        return Flameling()

    def create_evolved(self) -> Pyrodon:
        return Pyrodon()


class TransformCreatureFactory(CreatureFactory):
    """Factory of the shapeshifter family."""

    def create_base(self) -> Shiftling:
        return Shiftling()

    def create_evolved(self) -> Morphagon:
        return Morphagon()

"""The abstract Creature every entity of the combat sandbox derives from."""

from abc import ABC, abstractmethod


class Creature(ABC):
    """An entity with a name and a type, able to attack."""

    def __init__(self, name: str, creature_type: str) -> None:
        self.name: str = name
        self.creature_type: str = creature_type

    @abstractmethod
    def attack(self) -> str:
        """Return the message describing this creature's attack."""

    def describe(self) -> str:
        """Return the standard description built from name and type."""
        return f"{self.name} is a {self.creature_type} type Creature"

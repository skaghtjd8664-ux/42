"""Capabilities: abilities kept apart from the Creature hierarchy."""

from abc import ABC, abstractmethod


class TransformCapability(ABC):
    """The ability to switch into a battle form and back.

    It deliberately does not inherit from Creature: only the entities
    that really have this ability inherit from it, on top of Creature.
    """

    def __init__(self) -> None:
        self.transformed: bool = False

    @abstractmethod
    def transform(self) -> str:
        """Enter the transformed state and describe it."""

    @abstractmethod
    def revert(self) -> str:
        """Leave the transformed state and describe it."""

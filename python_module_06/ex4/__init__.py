"""The ex4 package exposes the battle strategies."""

from .aggressive import AggressiveStrategy
from .normal import NormalStrategy
from .strategy import BattleStrategy, InvalidStrategyError

__all__ = [
    "AggressiveStrategy",
    "BattleStrategy",
    "InvalidStrategyError",
    "NormalStrategy",
]

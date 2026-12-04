"""Transmutation recipes, one level deeper in the package."""

# Absolute imports: the full path from the top of the import system.
from alchemy.potions import strength_potion
from elements import create_fire

# Relative import: '..' climbs from alchemy.transmutation to alchemy.
from ..elements import create_air


def lead_to_gold() -> str:
    """Transmute lead into gold."""
    return ("Recipe transmuting Lead to Gold: "
            f"brew '{create_air()}' and '{strength_potion()}' "
            f"mixed with '{create_fire()}'")

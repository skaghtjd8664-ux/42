"""The light validator: it needs the spellbook to know what is allowed.

The cycle is broken by a deferred import: the spellbook is only
imported when validate_ingredients() is called, long after both
modules have finished loading. At module level, this file imports
nothing from the spellbook, so loading it never re-enters a
partially initialised module.
"""


def validate_ingredients(ingredients: str) -> str:
    """Return the ingredients followed by VALID or INVALID."""
    from .light_spellbook import light_spell_allowed_ingredients

    lowered: str = ingredients.lower()
    for allowed in light_spell_allowed_ingredients():
        if allowed in lowered:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"

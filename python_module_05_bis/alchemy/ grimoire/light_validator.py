def validate_ingredients(ingredients: str) -> str:
    # The spellbook imports this module at the top, so this module must not
    # import the spellbook at the top: the import is delayed until the
    # function is called, which breaks the cycle.
    from .light_spellbook import light_spell_allowed_ingredients

    lowered = ingredients.lower()
    for allowed in light_spell_allowed_ingredients():
        if allowed in lowered:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"

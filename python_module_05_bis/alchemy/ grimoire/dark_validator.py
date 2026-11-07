from .dark_spellbook import dark_spell_allowed_ingredients


def dark_validate_ingredients(ingredients: str) -> str:
    text = ingredients.lower()
    found = any(item in text for item in dark_spell_allowed_ingredients())
    verdict = "VALID" if found else "INVALID"
    return f"{ingredients} - {verdict}"

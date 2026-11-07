from .dark_validator import dark_validate_ingredients


def dark_spell_allowed_ingredients() -> list[str]:
    return ["bats", "frogs", "arsenic", "eyeball"]


def dark_spell_record(spell_name: str, ingredients: str) -> str:
    verdict = dark_validate_ingredients(ingredients)
    status = "rejected" if verdict.endswith("- INVALID") else "recorded"
    return f"Dark spell {status}: {spell_name} ({verdict})"

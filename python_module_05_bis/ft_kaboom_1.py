"""Kaboom 1: reach the dark spellbook directly and watch it explode."""


def main() -> None:
    """Entry point."""
    print("=== Kaboom 1 ===")
    print("Access to alchemy/grimoire/dark_spellbook.py directly")
    print("Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION")
    from alchemy.grimoire.dark_spellbook import dark_spell_record
    print(f"Testing record dark spell: "
          f"{dark_spell_record('Curse', 'bats and frogs')}")


if __name__ == "__main__":
    main()

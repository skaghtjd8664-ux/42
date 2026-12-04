"""Kaboom 0: record a light spell through the grimoire package."""

from alchemy import grimoire


def main() -> None:
    """Entry point."""
    print("=== Kaboom 0 ===")
    print("Using grimoire module directly")
    print("Testing record light spell: "
          f"{grimoire.light_spell_record('Fantasy', 'Earth, wind and fire')}")


if __name__ == "__main__":
    main()

"""Alembic 1: go through the alchemy package interface."""

import alchemy


def main() -> None:
    """Entry point."""
    print("=== Alembic 1 ===")
    print("Accessing the alchemy module using 'import alchemy'")
    print(f"Testing create_air: {alchemy.create_air()}")
    print("Now show that not all functions can be reached")
    print("This will raise an exception!")
    # create_earth exists in alchemy/elements.py, but alchemy/__init__.py
    # never brings it into the package namespace: this line must fail.
    print(f"Testing the hidden create_earth: {alchemy.create_earth()}")


if __name__ == "__main__":
    main()

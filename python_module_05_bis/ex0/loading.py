"""Stocking the reagents: check the declared external dependencies."""

import importlib
import sys
from types import ModuleType

# Each reagent declared in requirements.txt and pyproject.toml,
# with a short description of what it brings to the laboratory.
REAGENTS: dict[str, str] = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
}


def load_reagent(name: str) -> ModuleType | None:
    """Import a reagent by name, or return None if it is not installed."""
    try:
        return importlib.import_module(name)
    except ImportError:
        return None


def reagent_version(module: ModuleType) -> str:
    """Return the installed version of a reagent module."""
    version: object = getattr(module, "__version__", "unknown version")
    return str(version)


def mix_reagents(loaded: dict[str, ModuleType]) -> None:
    """Use both reagents together to prove they really work."""
    np: ModuleType = loaded["numpy"]
    pd: ModuleType = loaded["pandas"]
    doses = np.array([1.5, 2.5, 3.0, 5.0])
    frame = pd.DataFrame({"dose": doses})
    print(f"Test brew: {len(frame)} doses, mean dose = "
          f"{float(frame['dose'].mean()):.2f}")


def print_install_help(missing: list[str]) -> None:
    """Explain how to install the missing reagents with pip and Poetry."""
    names: str = " ".join(missing)
    print()
    print("Missing reagents detected! Install them with one of:")
    print()
    print("  pip:")
    print("    pip install -r ex0/requirements.txt")
    print(f"    (or only the missing ones: pip install {names})")
    print()
    print("  Poetry (from the ex0/ directory):")
    print("    poetry install")
    print(f"    (or to declare new ones: poetry add {names})")
    print("    then: poetry run python loading.py")


def print_pip_vs_poetry() -> None:
    """Show the difference between pip and Poetry dependency management."""
    print("pip vs Poetry:")
    print("  requirements.txt declares what to install; pip resolves it "
          "at install time.")
    print("  pyproject.toml declares the same constraints, and Poetry pins "
          "the resolved")
    print("  versions in poetry.lock so every install is identical.")
    print("  Poetry also creates and manages the virtual environment "
          "for you,")
    print("  while pip installs into whatever environment is active.")


def main() -> None:
    """Entry point."""
    print()
    print("REAGENT STATUS: Loading reagents...")
    print()
    print(f"Interpreter: {sys.executable}")
    print()
    print("Checking dependencies:")

    loaded: dict[str, ModuleType] = {}
    missing: list[str] = []
    for name, description in REAGENTS.items():
        module: ModuleType | None = load_reagent(name)
        if module is None:
            print(f"[MISSING] {name} - not installed")
            missing.append(name)
        else:
            print(f"[OK] {name} ({reagent_version(module)}) - {description}")
            loaded[name] = module

    print()
    print_pip_vs_poetry()

    if missing:
        print_install_help(missing)
        print()
        print(f"{len(missing)} reagent(s) missing. "
              "The laboratory cannot brew yet.")
        return

    print()
    mix_reagents(loaded)
    print()
    print("All reagents present and accounted for.")


if __name__ == "__main__":
    main()

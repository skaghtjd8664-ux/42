import importlib

REAGENTS: list[tuple[str, str]] = [
    ("pandas", "Data manipulation"),
    ("numpy", "Numerical computation"),
]


def check_reagent(name: str, purpose: str) -> bool:
    try:
        module = importlib.import_module(name)
    except ImportError:
        print(f"[MISSING] {name} - {purpose} unavailable")
        return False
    except Exception as e:
        print(f"[BROKEN] {name} - could not be loaded: {e}")
        return False
    version = getattr(module, "__version__", "unknown")
    print(f"[OK] {name} ({version}) - {purpose} ready")
    return True


def main() -> None:
    print()
    print("REAGENT STATUS: Loading reagents...")
    print()
    print("Checking dependencies:")
    missing = [name for name, purpose in REAGENTS
               if not check_reagent(name, purpose)]

    print()
    print("pip vs Poetry:")
    print("  requirements.txt declares what to install; "
          "pip resolves it at install time.")
    print("  pyproject.toml declares the same constraints, "
          "and Poetry pins the resolved")
    print("  versions in poetry.lock so every install is identical.")
    print()

    if not missing:
        print("All reagents present and accounted for.")
        return

    print(f"Missing reagents: {', '.join(missing)}")
    print("Install them with one of the two tools of the trade:")
    print("  pip:    pip install -r ex0/requirements.txt")
    print("  Poetry: poetry install")
    print("          poetry run python ex0/loading.py")
    print()
    print("Then run this program again.")


if __name__ == "__main__":
    main()

"""The Sealed Laboratory: detect whether we run inside a virtual env."""

import os
import site
import sys


def in_virtual_env() -> bool:
    """Return True when the interpreter runs inside a virtual environment.

    A venv interpreter has its own sys.prefix (the venv folder), while
    sys.base_prefix still points at the Python installation it was
    created from. Outside a venv, both are the same.
    """
    return sys.prefix != sys.base_prefix


def global_site_packages() -> str:
    """Build the site-packages path of the base (global) installation."""
    version: str = f"python{sys.version_info.major}.{sys.version_info.minor}"
    if os.name == "nt":
        return os.path.join(sys.base_prefix, "Lib", "site-packages")
    return os.path.join(sys.base_prefix, "lib", version, "site-packages")


def current_site_packages() -> list[str]:
    """Return the site-packages directories of the running interpreter."""
    return site.getsitepackages()


def show_outside() -> None:
    """Print the report for an interpreter running in the open."""
    print("LABORATORY STATUS: You are working in the open")
    print()
    print(f"Current Python: {sys.executable}")
    print("Virtual Environment: None detected")
    print()
    print("WARNING: You are in the global environment!")
    print("Every reagent you install here leaks into the whole system.")
    print()
    print("Global reagent installation paths:")
    for path in current_site_packages():
        print(f"  {path}")
    print(f"User reagent installation path:\n  {site.getusersitepackages()}")
    print()
    print("To seal the laboratory, run:")
    print("python3 -m venv lab_env")
    print("source lab_env/bin/activate # On Unix")
    print("lab_env\\Scripts\\activate  # On Windows")
    print()
    print("Then run this program again.")


def show_inside() -> None:
    """Print the report for an interpreter running inside a venv."""
    env_path: str = sys.prefix
    env_name: str = os.path.basename(env_path)
    print("LABORATORY STATUS: The laboratory is sealed")
    print()
    print(f"Current Python: {sys.executable}")
    print(f"Virtual Environment: {env_name}")
    print(f"Environment Path: {env_path}")
    print()
    print("SUCCESS: You are working in an isolated environment!")
    print("Safe to install reagents without affecting")
    print("the global system.")
    print()
    print("Reagent installation path:")
    for path in current_site_packages():
        print(path)
    print()
    print("Global installation path (untouched from inside the lab):")
    print(global_site_packages())
    print(f"Base Python: {sys.base_prefix}")


def main() -> None:
    """Entry point."""
    print()
    if in_virtual_env():
        show_inside()
    else:
        show_outside()


if __name__ == "__main__":
    main()

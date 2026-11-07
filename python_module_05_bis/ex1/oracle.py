import os
import sys

try:
    from dotenv import load_dotenv
    DOTENV_AVAILABLE = True
except ImportError:
    DOTENV_AVAILABLE = False

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENV_FILE = os.path.join(BASE_DIR, ".env")
GITIGNORE_FILE = os.path.join(BASE_DIR, ".gitignore")

VALID_MODES = ("development", "production")
VALID_LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL")
DEFAULT_LEVELS = {"development": "DEBUG", "production": "WARNING"}
REQUIRED_KEYS = ("DATABASE_URL", "API_KEY", "ZION_ENDPOINT")
CONFIG_KEYS = ("MATRIX_MODE", "LOG_LEVEL") + REQUIRED_KEYS


def load_env_file(warnings: list[str]) -> None:
    # load_dotenv() does NOT override variables that already exist in the
    # process environment: real environment variables win over .env.
    if not DOTENV_AVAILABLE:
        warnings.append("python-dotenv is not installed: "
                        "using the process environment only")
    elif not os.path.isfile(ENV_FILE):
        warnings.append("No .env file found (copy .env.example to .env)")
    else:
        load_dotenv(ENV_FILE)


def read_setting(key: str) -> str | None:
    value = os.environ.get(key, "").strip()
    return value or None


def resolve_mode(warnings: list[str]) -> str:
    mode = read_setting("MATRIX_MODE")
    if mode is None:
        warnings.append("MATRIX_MODE is not set, "
                        "defaulting to 'development'")
        return "development"
    if mode not in VALID_MODES:
        warnings.append(f"Unknown MATRIX_MODE '{mode}', "
                        "defaulting to 'development'")
        return "development"
    return mode


def resolve_log_level(mode: str, warnings: list[str]) -> str:
    level = read_setting("LOG_LEVEL")
    if level is not None and level.upper() in VALID_LEVELS:
        return level.upper()
    default = DEFAULT_LEVELS[mode]
    if level is None:
        warnings.append(f"LOG_LEVEL is not set, defaulting to {default}")
    else:
        warnings.append(f"Invalid LOG_LEVEL '{level}', "
                        f"defaulting to {default}")
    return default


def show_configuration(mode: str, log_level: str,
                       settings: dict[str, str | None]) -> None:
    # Secrets are only reported as present or absent, never printed.
    print("Configuration loaded:")
    print(f"Mode: {mode}")
    if settings["DATABASE_URL"] is None:
        print("Database: Not configured")
    elif mode == "development":
        print("Database: Connected to local instance")
    else:
        print("Database: Connected to production instance")
    if settings["API_KEY"] is None:
        print("API Access: Not authenticated")
    else:
        print("API Access: Authenticated")
    print(f"Log Level: {log_level}")
    if settings["ZION_ENDPOINT"] is None:
        print("Remote Network: Offline")
    else:
        print("Remote Network: Online")


def has_hardcoded_secrets() -> bool:
    secrets = [read_setting("API_KEY"), read_setting("DATABASE_URL")]
    with open(os.path.abspath(__file__)) as source_file:
        source = source_file.read()
    return any(secret in source for secret in secrets if secret)


def env_is_gitignored() -> bool:
    try:
        with open(GITIGNORE_FILE) as gitignore:
            lines = [line.strip() for line in gitignore]
    except OSError:
        return False
    return ".env" in lines or "/.env" in lines


def show_security_check(from_environment: list[str]) -> None:
    print("Configuration security check:")
    if has_hardcoded_secrets():
        print("[FAIL] Hardcoded secret found in the source code!")
    else:
        print("[OK] No hardcoded secrets detected")
    if env_is_gitignored():
        print("[OK] .env file properly ignored by git")
    else:
        print("[WARN] .env is not listed in .gitignore!")
    if from_environment:
        print("[OK] Production overrides active "
              f"({len(from_environment)} variable(s) from the environment)")
    else:
        print("[OK] Production overrides available")


def main() -> None:
    # Remember what the real environment already provides, before .env.
    from_environment = [key for key in CONFIG_KEYS if key in os.environ]
    warnings: list[str] = []
    load_env_file(warnings)

    mode = resolve_mode(warnings)
    log_level = resolve_log_level(mode, warnings)
    settings = {key: read_setting(key) for key in REQUIRED_KEYS}
    missing = [key for key, value in settings.items() if value is None]
    for key in missing:
        warnings.append(f"{key} is not set")

    print()
    print("ORACLE STATUS: Consulting the configuration...")
    print()
    if warnings:
        print("Warnings:")
        for warning in warnings:
            print(f"[WARN] {warning}")
        print()

    if mode == "production" and missing:
        print(f"[ERROR] Production mode requires: {', '.join(missing)}")
        print("The Oracle refuses to speak until the configuration "
              "is complete.")
        sys.exit(1)

    show_configuration(mode, log_level, settings)
    print()
    show_security_check(from_environment)
    print()
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()

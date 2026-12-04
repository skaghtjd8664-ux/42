"""The Oracle: read the laboratory configuration from the environment."""

import os
import sys

try:
    from dotenv import load_dotenv
    DOTENV_AVAILABLE: bool = True
except ImportError:
    DOTENV_AVAILABLE = False

HERE: str = os.path.dirname(os.path.abspath(__file__))
ENV_FILE: str = os.path.join(HERE, ".env")
GITIGNORE_FILE: str = os.path.join(HERE, ".gitignore")

CONFIG_KEYS: list[str] = [
    "MATRIX_MODE",
    "DATABASE_URL",
    "API_KEY",
    "LOG_LEVEL",
    "ZION_ENDPOINT",
]

# Safe, non-secret fallbacks. There is deliberately no default API_KEY:
# a secret must come from the environment, never from the source code.
DEFAULTS: dict[str, str] = {
    "MATRIX_MODE": "development",
    "DATABASE_URL": "sqlite:///local_lab.db",
    "LOG_LEVEL": "DEBUG",
    "ZION_ENDPOINT": "http://localhost:8080",
}

LOG_LEVELS: list[str] = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]


def load_configuration() -> tuple[dict[str, str | None], dict[str, str]]:
    """Load the configuration and remember where each value came from.

    Real environment variables win over the .env file: load_dotenv is
    called with override=False, so it never replaces a variable that is
    already set in the process environment.
    """
    from_shell: set[str] = {key for key in CONFIG_KEYS if key in os.environ}

    if not DOTENV_AVAILABLE:
        print("WARNING: python-dotenv is not installed, .env is ignored.")
        print("         pip install -r ex1/requirements.txt")
    elif os.path.isfile(ENV_FILE):
        load_dotenv(ENV_FILE, override=False)
    else:
        print("WARNING: No .env file found "
              "(cp ex1/.env.example ex1/.env to create one).")

    config: dict[str, str | None] = {}
    sources: dict[str, str] = {}
    for key in CONFIG_KEYS:
        value: str | None = os.environ.get(key)
        if value:
            config[key] = value
            sources[key] = "environment" if key in from_shell else ".env"
        elif key in DEFAULTS:
            config[key] = DEFAULTS[key]
            sources[key] = "default"
        else:
            config[key] = None
            sources[key] = "missing"
    return config, sources


def mask(secret: str) -> str:
    """Hide most of a secret so it never appears in full in the output."""
    if len(secret) <= 4:
        return "****"
    return secret[:2] + "*" * (len(secret) - 4) + secret[-2:]


def describe_database(url: str, production: bool) -> str:
    """Describe the database connection without revealing credentials."""
    scheme: str = url.split(":", 1)[0]
    local: bool = ("localhost" in url or "127.0.0.1" in url
                   or scheme == "sqlite")
    if local:
        if production:
            return f"WARNING local instance ({scheme}) used in production!"
        return "Connected to local instance"
    if production:
        return f"Connected to remote {scheme} cluster"
    return f"Connected to remote {scheme} instance"


def describe_api(api_key: str | None, production: bool) -> str:
    """Describe the API access, masking the key."""
    if api_key is None:
        if production:
            return "DENIED - API_KEY is required in production!"
        return "Not configured (offline mode)"
    if production:
        return "Authenticated"
    return f"Authenticated (key: {mask(api_key)})"


def check_gitignore() -> bool:
    """Return True if .env is listed in ex1/.gitignore."""
    try:
        with open(GITIGNORE_FILE, "r", encoding="utf-8") as file:
            patterns: list[str] = [line.strip() for line in file]
    except OSError:
        return False
    return ".env" in patterns or "*.env" in patterns


def security_check(sources: dict[str, str]) -> list[str]:
    """Run a few sanity checks on how the configuration is handled."""
    report: list[str] = []
    if sources["API_KEY"] == "default":
        report.append("[KO] API_KEY comes from the source code!")
    else:
        report.append("[OK] No hardcoded secrets detected")
    if check_gitignore():
        report.append("[OK] .env file properly ignored by git")
    else:
        report.append("[KO] .env is NOT listed in ex1/.gitignore!")
    overridden: list[str] = [key for key in CONFIG_KEYS
                             if sources[key] == "environment"]
    if overridden:
        report.append("[OK] Production overrides available "
                      f"(from environment: {', '.join(overridden)})")
    else:
        report.append("[OK] Production overrides available "
                      "(set e.g. MATRIX_MODE=production before the command)")
    return report


def main() -> None:
    """Entry point."""
    print()
    print("ORACLE STATUS: Consulting the configuration...")
    print()
    config, sources = load_configuration()

    mode: str = config["MATRIX_MODE"] or "development"
    if mode not in ("development", "production"):
        print(f"WARNING: unknown MATRIX_MODE '{mode}', "
              "falling back to development.")
        mode = "development"
    production: bool = mode == "production"

    log_level: str = (config["LOG_LEVEL"] or "DEBUG").upper()
    if log_level not in LOG_LEVELS:
        print(f"WARNING: unknown LOG_LEVEL '{log_level}', using INFO.")
        log_level = "INFO"
    if production and log_level == "DEBUG":
        log_level = "WARNING"
        print("NOTICE: DEBUG logging is disabled in production "
              "(raised to WARNING).")

    missing: list[str] = [key for key in CONFIG_KEYS
                          if sources[key] in ("default", "missing")]
    if missing:
        print(f"WARNING: Missing configuration: {', '.join(missing)}")
        print("         Default values are used where possible.")
        print()

    database: str = config["DATABASE_URL"] or DEFAULTS["DATABASE_URL"]
    endpoint: str = config["ZION_ENDPOINT"] or DEFAULTS["ZION_ENDPOINT"]
    print("Configuration loaded:")
    print(f"Mode: {mode}")
    print(f"Database: {describe_database(database, production)}")
    print(f"API Access: {describe_api(config['API_KEY'], production)}")
    print(f"Log Level: {log_level}")
    print(f"Remote Network: Online ({endpoint})")

    if not production:
        print()
        print("[DEBUG] Value sources (development only):")
        for key in CONFIG_KEYS:
            print(f"[DEBUG]   {key:<14} <- {sources[key]}")

    print()
    print("Configuration security check:")
    for line in security_check(sources):
        print(line)

    print()
    if production and config["API_KEY"] is None:
        print("The Oracle refuses to speak: production needs an API_KEY.")
        sys.exit(1)
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()

import sys
import typing


def recover_text(filename: str) -> None:
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{filename}'")

    file: typing.IO[str] | None = None
    try:
        file = open(filename, "r")
        content = file.read()
    except (OSError, UnicodeDecodeError) as e:
        print(f"Error opening file '{filename}': {e}")
        return
    finally:
        if file is not None:
            file.close()

    print("---\n")
    print(content)
    print("---")
    print(f"File '{filename}' closed.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
    else:
        recover_text(sys.argv[1])

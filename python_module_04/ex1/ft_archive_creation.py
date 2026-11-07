import sys
import typing


def read_archive(filename: str) -> str | None:
    print(f"Accessing file '{filename}'")

    file: typing.IO[str] | None = None
    try:
        file = open(filename, "r")
        content = file.read()
    except (OSError, UnicodeDecodeError) as e:
        print(f"Error opening file '{filename}': {e}")
        return None
    finally:
        if file is not None:
            file.close()

    print("---\n")
    print(content)
    print("---")
    print(f"File '{filename}' closed.")
    return content


def transform(content: str) -> str:
    result = ""
    for line in content.splitlines():
        result += line + "#\n"
    return result


def save_archive(filename: str, content: str) -> None:
    print(f"Saving data to '{filename}'")

    file: typing.IO[str] | None = None
    try:
        file = open(filename, "w")
        file.write(content)
    except OSError as e:
        print(f"Error opening file '{filename}': {e}")
        print("Data not saved.")
        return
    finally:
        if file is not None:
            file.close()

    print(f"Data saved in file '{filename}'.")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return

    print("=== Cyber Archives Recovery & Preservation ===")
    content = read_archive(sys.argv[1])
    if content is None:
        return

    print("\nTransform data:")
    print("---\n")
    new_content = transform(content)
    print(new_content)
    print("---")

    try:
        new_name = input("Enter new file name (or empty): ")
    except EOFError:
        new_name = ""

    if new_name == "":
        print("Not saving data.")
    else:
        save_archive(new_name, new_content)


if __name__ == "__main__":
    main()

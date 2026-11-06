import sys
import typing


def print_error(message: str) -> None:
    sys.stderr.write(f"[STDERR] {message}\n")


def read_archive(filename: str) -> str | None:
    print(f"Accessing file '{filename}'")

    file: typing.IO[str] | None = None
    try:
        file = open(filename, "r")
        content = file.read()
    except (OSError, UnicodeDecodeError) as e:
        print_error(f"Error opening file '{filename}': {e}")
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
        print_error(f"Error opening file '{filename}': {e}")
        print("Data not saved.")
        return
    finally:
        if file is not None:
            file.close()

    print(f"Data saved in file '{filename}'.")


def ask_file_name() -> str:
    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    return sys.stdin.readline().strip()


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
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

    new_name = ask_file_name()
    if new_name == "":
        print("Not saving data.")
    else:
        save_archive(new_name, new_content)


if __name__ == "__main__":
    main()

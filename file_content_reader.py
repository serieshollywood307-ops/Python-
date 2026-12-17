from pathlib import Path


def main():
    raw_path = input("Enter the file name or path to read: ").strip()
    if not raw_path:
        print("Please enter a file path.")
        return

    path = Path(raw_path).expanduser()
    if not path.is_file():
        print("File not found or the path is not a regular file.")
        return

    try:
        data = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        print(f"Could not read the file: {error}")
        return

    print("\n--- File contents ---\n")
    print(data)


if __name__ == "__main__":
    main()

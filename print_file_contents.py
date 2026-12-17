from pathlib import Path


def main():
    path = Path(__file__).resolve().with_name("giri.txt")
    try:
        content = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        print(f"Could not read {path.name}: {error}")
        return

    print("--- File contents ---")
    print(content)


if __name__ == "__main__":
    main()

from pathlib import Path


def main():
    output_path = Path(__file__).resolve().with_name("giri.txt")
    example_statuses = (
        "Example only (not verified by a scan): Port 80 is OPEN\n"
        "Example only (not verified by a scan): Port 443 is OPEN\n"
    )
    try:
        output_path.write_text(example_statuses, encoding="utf-8")
    except OSError as error:
        print(f"Could not write example status file: {error}")
        return
    print(f"Wrote example port statuses to {output_path}.")


if __name__ == "__main__":
    main()

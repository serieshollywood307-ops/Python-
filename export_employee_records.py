import csv
from pathlib import Path

EMPLOYEES = [
    ["Ram", 35, "male", 50000], ["Amit", 28, "male", 45000],
    ["Priya", 32, "female", 55000],
    ["Neha", 26, "female", 40000],
    ["Rahul", 30, "male", 48000],
    ["Anjali", 29, "female", 52000],
    ["Vikas", 38, "male", 65000],
    ["Pooja", 27, "female", 42000],
    ["Aman", 34, "male", 58000],
    ["Sneha", 31, "female", 60000],
]


def main():
    output_path = Path.cwd() / "emp.csv"
    try:
        with output_path.open("x", newline="", encoding="utf-8") as output_file:
            csv.writer(output_file).writerows(EMPLOYEES)
    except FileExistsError:
        print(f"{output_path} already exists; it was not overwritten.")
    except OSError as error:
        print(f"Could not write employee records: {error}")
    else:
        print(f"Wrote {len(EMPLOYEES)} employee records to {output_path}.")


if __name__ == "__main__":
    main()

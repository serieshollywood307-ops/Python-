MAX_REPETITIONS = 10_000


def main():
    text = input("Enter the text to print: ")
    try:
        count = int(input("How many times (0–10000): ").strip())
    except ValueError:
        print("Please enter a whole-number count.")
        return

    if not 0 <= count <= MAX_REPETITIONS:
        print(f"Count must be between 0 and {MAX_REPETITIONS}.")
        return
    for index in range(1, count + 1):
        print(f"{index}.{text}")


if __name__ == "__main__":
    main()

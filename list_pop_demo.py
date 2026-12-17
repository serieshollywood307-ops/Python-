def main():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    print("Current list:", numbers)
    try:
        index = int(input(f"Enter an index to remove (0–{len(numbers) - 1}): ").strip())
    except ValueError:
        print("Please enter a whole-number index.")
        return

    try:
        removed = numbers.pop(index)
    except IndexError:
        print("That index is outside the list.")
        return
    print(f"Removed {removed}. Updated list: {numbers}")


if __name__ == "__main__":
    main()

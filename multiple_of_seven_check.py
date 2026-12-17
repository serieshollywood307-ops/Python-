def main():
    try:
        number = int(input("Enter a whole number to check: ").strip())
    except ValueError:
        print("Please enter a valid whole number.")
        return

    if number % 7 == 0:
        print(f"{number} is a multiple of 7.")
    else:
        print(f"{number} is not a multiple of 7.")


if __name__ == "__main__":
    main()

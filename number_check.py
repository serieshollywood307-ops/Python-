def main():
    try:
        number = int(input("Enter your number: ").strip())
    except ValueError:
        print("Please enter a valid whole number.")
        return

    if number <= 5:
        print("okk")
    else:
        print("Number sahi h")


if __name__ == "__main__":
    main()

def main():
    try:
        dividend = int(input("Enter the number: ").strip())
        divisor = int(input("Enter the divisor: ").strip())
    except ValueError:
        print("Please enter whole numbers only.")
        return

    if divisor == 0:
        print("The divisor cannot be zero.")
        return
    print(dividend // divisor)


if __name__ == "__main__":
    main()

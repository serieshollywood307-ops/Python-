def check_even_odd(number):
    return "Even Number" if number % 2 == 0 else "Odd Number"


def main():
    try:
        user_num = int(input("Enter the number: ").strip())
    except ValueError:
        print("Please enter a valid whole number.")
        return
    print(check_even_odd(user_num))


if __name__ == "__main__":
    main()

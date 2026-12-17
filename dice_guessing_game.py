import random


def main():
    computer_number = random.randint(1, 6)
    print("------------ Dice Roll Game ------------")
    try:
        guess = int(input("Guess a number from 1 to 6: ").strip())
    except ValueError:
        print("Please enter a whole number.")
        return

    if not 1 <= guess <= 6:
        print("Your guess must be between 1 and 6.")
    elif guess == computer_number:
        print("You won!")
    else:
        print(f"Not this time. The dice showed {computer_number}.")


if __name__ == "__main__":
    main()

import random


def play_game():
    number = random.randint(1, 10)
    while True:
        try:
            guess = int(input("Guess a number from 1 to 10: ").strip())
        except ValueError:
            print("Please enter a whole number.")
            continue

        if not 1 <= guess <= 10:
            print("Your guess must be between 1 and 10.")
        elif guess == number:
            print("Correct—you guessed it!")
            return
        else:
            print("Not correct; try again.")


if __name__ == "__main__":
    play_game()

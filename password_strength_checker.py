from getpass import getpass


def check_password(password):
    if len(password) >= 8:
        return "Meets the 8-character minimum; length alone does not prove strength."
    return "Does not meet the 8-character minimum."


def main():
    user_input = getpass("Enter a password (input is hidden): ")
    print(check_password(user_input))


if __name__ == "__main__":
    main()

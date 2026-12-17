STATUS_MESSAGES = {
    400: "Bad Request",
    401: "Unauthorized",
    501: "Not Implemented",
}


def main():
    try:
        status_code = int(input("Enter status code 400, 401, or 501: ").strip())
    except ValueError:
        print("Please enter a whole-number status code.")
        return
    print(STATUS_MESSAGES.get(status_code, "Unsupported status code"))


if __name__ == "__main__":
    main()

def main():
    print("---- HELLO, I'M A CHATBOT ----")
    feeling = input("Hello, how are you? ").strip().lower()
    if feeling == "good":
        print("Glad to hear it!")
    else:
        print("I hope your day gets better.")
    input("What else is going on? ")


if __name__ == "__main__":
    main()

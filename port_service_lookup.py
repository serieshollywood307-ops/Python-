PORT_SERVICES = {
    80: "HTTP",
    22: "SSH",
}


def main():
    try:
        port = int(input("Enter a port number (for example, 80 or 22): ").strip())
    except ValueError:
        print("Please enter a valid whole-number port.")
        return

    if not 1 <= port <= 65535:
        print("A TCP/UDP port must be between 1 and 65535.")
        return
    print(PORT_SERVICES.get(port, "Unknown port"))


if __name__ == "__main__":
    main()

import ipaddress


class Target:
    def __init__(self, ip):
        self.ip_address = ip


def main():
    raw_ip = input("Enter an IP address: ").strip()
    try:
        normalized_ip = str(ipaddress.ip_address(raw_ip))
    except ValueError:
        print("Please enter a valid IPv4 or IPv6 address.")
        return

    target = Target(normalized_ip)
    print(f"Target IP: {target.ip_address}")


if __name__ == "__main__":
    main()

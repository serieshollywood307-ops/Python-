import errno
import socket

PORTS_TO_CHECK = [50, 5050, 80, 8080, 21, 20, 443, 3306]


def main():
    host = input("Enter a host you own or are authorized to test: ").strip()
    if not host:
        print("Please enter a host name or IP address.")
        return
    print("Only scan systems for which you have explicit permission.")

    for port in PORTS_TO_CHECK:
        try:
            with socket.create_connection((host, port), timeout=1.0):
                print(f"[+] Port {port} is open.")
        except ConnectionRefusedError:
            print(f"[-] Port {port} is closed.")
        except socket.timeout:
            print(f"[?] Port {port}: connection timed out; status is unknown.")
        except OSError as error:
            if error.errno == errno.ECONNREFUSED:
                print(f"[-] Port {port} is closed.")
            else:
                print(f"[?] Port {port}: could not determine status ({error}).")


if __name__ == "__main__":
    main()

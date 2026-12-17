import os
from getpass import getpass


def main():
    admin_password = os.environ.get("ADMIN_PASSWORD")
    worker_password = os.environ.get("WORKER_PASSWORD")
    if not admin_password or not worker_password:
        print("Set ADMIN_PASSWORD and WORKER_PASSWORD environment variables first.")
        return

    role = input("Enter your role (Admin/Worker): ").strip()
    password = getpass("Enter your password (input is hidden): ")

    if role == "Admin" and password == admin_password:
        print("Admin login successful.")
    elif role == "Worker" and password == worker_password:
        print("Worker login successful.")
    else:
        print("Invalid role or password.")


if __name__ == "__main__":
    main()

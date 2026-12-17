import re

import requests

USERNAME_PATTERN = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$")


def main():
    user = input("Enter your GitHub username: ").strip()
    if not USERNAME_PATTERN.fullmatch(user):
        print("Enter a valid GitHub username (1–39 letters, numbers, or internal hyphens).")
        return

    try:
        response = requests.get(f"https://api.github.com/users/{user}", timeout=10)
        if response.status_code == 404:
            print("GitHub user not found.")
            return
        response.raise_for_status()
        data = response.json()
    except (requests.exceptions.RequestException, ValueError):
        print("Could not retrieve a valid GitHub profile response.")
        return

    if not isinstance(data, dict) or not data.get("login"):
        print("GitHub returned an unexpected profile response.")
        return

    print("--- GITHUB USER PROFILE ---")
    print("Username:", data.get("login", "N/A"))
    print("Name:", data.get("name") or "N/A")
    print("Location:", data.get("location") or "N/A")
    print("Public Repositories:", data.get("public_repos", "N/A"))
    print("Followers:", data.get("followers", "N/A"))


if __name__ == "__main__":
    main()

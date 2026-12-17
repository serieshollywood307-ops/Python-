import requests

API_URL = "https://api.github.com/users/octocat"


def main():
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        data = response.json()
    except (requests.exceptions.RequestException, ValueError):
        print("Could not retrieve a valid GitHub profile response.")
        return

    if not isinstance(data, dict) or not data.get("login"):
        print("GitHub returned an unexpected profile response.")
        return
    print(data)


if __name__ == "__main__":
    main()

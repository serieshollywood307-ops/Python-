import requests

URL = "https://httpbin.org/post"
HEADERS = {
    "Content-Type": "application/json",
    "User-Agent": "ExampleTermuxApp/1.0",
}
PAYLOAD = {
    "username": "example_user",
    "role": "example",
    "skills": ["python", "networking"],
}


def main():
    try:
        response = requests.post(URL, json=PAYLOAD, headers=HEADERS, timeout=10)
        response.raise_for_status()
        result = response.json()
    except requests.exceptions.RequestException:
        print("The test request failed. Check the network and try again.")
        return
    except ValueError:
        print("The test server returned invalid JSON.")
        return

    print("=== RESPONSE FROM SERVER ===")
    print("Sent headers:", result.get("headers"))
    print("Sent data:", result.get("json"))
    print("============================")


if __name__ == "__main__":
    main()

from urllib.parse import urlparse

import requests


def main():
    raw_url = input("Enter a website address: ").strip()
    if not raw_url:
        print("Please enter a website address.")
        return

    url = raw_url if urlparse(raw_url).scheme else f"https://{raw_url}"
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        print("Enter a valid http:// or https:// website address.")
        return

    try:
        response = requests.get(url, timeout=10)
        print(response.status_code)
    except requests.exceptions.RequestException:
        print("Could not check the website. Verify the address and try again.")


if __name__ == "__main__":
    main()

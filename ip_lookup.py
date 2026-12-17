import requests


def lookup_ip(ip_address=""):
    """Look up an IP/domain through ip-api.com; the target is sent to that provider."""
    url = f"http://ip-api.com/json/{ip_address}"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.Timeout:
        print("[!] The lookup timed out.")
        return
    except requests.exceptions.RequestException:
        print("[!] Could not reach the lookup service.")
        return
    except ValueError:
        print("[!] The lookup service returned invalid JSON.")
        return

    if not isinstance(data, dict):
        print("[!] The lookup service returned an unexpected response.")
        return
    if data.get("status") != "success":
        print(f"[!] Lookup failed: {data.get('message', 'unknown error')}")
        return

    print("\n================ IP DETAILS ================")
    print(f"IP Address  : {data.get('query', 'N/A')}")
    print(f"Country     : {data.get('country', 'N/A')} ({data.get('countryCode', 'N/A')})")
    print(f"Region/State: {data.get('regionName', 'N/A')}")
    print(f"City        : {data.get('city', 'N/A')}")
    print(f"ZIP Code    : {data.get('zip', 'N/A')}")
    print(f"ISP         : {data.get('isp', 'N/A')}")
    print(f"Org / Host  : {data.get('org', 'N/A')}")
    print(f"Coordinates : Lat {data.get('lat', 'N/A')}, Lon {data.get('lon', 'N/A')}")
    print("============================================\n")


def main():
    print("--- TERMUX IP LOOKUP TOOL ---")
    print("The entered target is sent to ip-api.com; do not submit sensitive addresses.")
    target_ip = input("Enter target IP/domain (or press Enter for your own IP): ").strip()
    lookup_ip(target_ip)


if __name__ == "__main__":
    main()

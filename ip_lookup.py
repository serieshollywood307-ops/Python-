import requests

def lookup_ip(ip_address=""):
    # Agar ip_address khali chhodoge (default), toh API tumhari khud ki IP ka lookup karegi.
    url = f"http://ip-api.com/json/{ip_address}"
    
    try:
        # Timeout 5 sec rakha hai taaki slow internet par hang na ho
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            
            # API response status check
            if data.get("status") == "success":
                print("\n================ IP DETAILS ================")
                print(f"IP Address  : {data.get('query')}")
                print(f"Country     : {data.get('country')} ({data.get('countryCode')})")
                print(f"Region/State: {data.get('regionName')}")
                print(f"City        : {data.get('city')}")
                print(f"ZIP Code    : {data.get('zip')}")
                print(f"ISP         : {data.get('isp')}")
                print(f"Org / Host  : {data.get('org')}")
                print(f"Coordinates : Lat {data.get('lat')}, Lon {data.get('lon')}")
                print("============================================\n")
            else:
                print(f"\n[!] Error: Invalid IP or domain! Message: {data.get('message')}")
        else:
            print(f"\n[!] HTTP Error: Server responded with status {response.status_code}")

    except requests.exceptions.Timeout:
        print("\n[!] Timeout Error: Server response lene me time lag gaya.")
    except requests.exceptions.ConnectionError:
        print("\n[!] Connection Error: Internet check karo!")

# --- Main Program ---
print("--- TERMUX IP LOOKUP TOOL ---")
target_ip = input("Enter Target IP/Domain (Press Enter for your own IP): ").strip()

# Target IP pass kar rahe hain
lookup_ip(target_ip)


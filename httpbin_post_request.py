import requests

# 1. Server URL (httpbin.org ek free testing server hai)
url = "https://httpbin.org/post"

# 2. Custom Headers (Server ko bata rahe hain ki hum JSON bhej rahe hain aur custom User-Agent set kar rahe hain)
headers = {
    "Content-Type": "application/json",
    "User-Agent": "MyTermuxApp/1.0",
    "Authorization": "Bearer my_secret_token_123"
}

# 3. Payload (Jo Data hum server ko bhejna chahte hain)
payload = {
    "username": "shivansh",
    "role": "admin",
    "skills": ["python", "networking"]
}

try:
    # 4. POST Request bhej rahe hain (json=payload parameter automatic dict ko JSON string banata hai)
    response = requests.post(url, json=payload, headers=headers, timeout=5)

    if response.status_code == 200:
        print("=== RESPONSE FROM SERVER ===")
        res_data = response.json()
        
        # httpbin server dikhata hai ki usko humare dwara kya received hua
        print("[+] Sent Headers :", res_data.get("headers"))
        print("[+] Sent Data    :", res_data.get("json"))
        print("============================")
    else:
        print(f"[!] Server Error Code: {response.status_code}")

except requests.exceptions.ConnectionError:
    print("[!] Internet Connection Error!")


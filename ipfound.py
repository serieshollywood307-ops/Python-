import socket

domain = input("Enter Website Domain (e.g. google.com): ")

try:
    ip_address = socket.gethostbyname(domain)
    
    print(f"\n[+] Domain : {domain}")
    print(f"[+] IP     : {ip_address}")

except socket.gaierror:
    print("\n[!] Error: Invalid domain name or no internet!")


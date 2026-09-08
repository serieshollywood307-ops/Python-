import socket
import sys
import time

user_ip = input("Enter the website name :- ")

port_num = [50, 5050, 80, 8080, 21, 20, 443, 3306]

for port in port_num:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1.0)   
    
    result = s.connect_ex((user_ip, port))

    if result == 0:
        print(f"\n[+] The {port} port is OPEN!")
        
        try:
            if port == 80 or port == 8080:
                s.send(b"HEAD / HTTP/1.1\r\nHost: " + user_ip.encode() + b"\r\n\r\n")
            
            banner = s.recv(1024)
            print(f"    Banner: {banner.decode('utf-8', errors='ignore').strip()}")
        except:
            print("    Banner: Could not grab banner (No initial response or timeout)")

    else:
        print(f"[-] The {port} port is closed")

s.close()

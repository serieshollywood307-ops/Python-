# Parent Class
class NetworkDevice:
    def __init__(self, ip):
        self.ip = ip

    def ping(self):
        print(f"Pinging {self.ip}...")

# Child Class (Inheriting NetworkDevice)
class Router(NetworkDevice):
    def __init__(self, ip, brand):
        super().__init__(ip)  # Parent class ka constructor call kiya
        self.brand = brand

    def show_info(self):
        print(f"Brand: {self.brand} | IP: {self.ip}")

# Object creation
r1 = Router("192.168.1.1", "Cisco")
r1.ping()       # Parent class ka method chalega
r1.show_info()  # Child class ka method chalega


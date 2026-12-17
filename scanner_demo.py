class Scanner:
    # 1. Setup constructor
    def __init__(self, target_ip, ports):
        self.target_ip = target_ip  # IP save kar rahe hain
        self.ports = ports          # Ports list save kar rahe hain

    # 2. Display function
    def show_target(self):
        print("Target IP:", self.target_ip)
        print("Scanning Ports:", self.ports)

# 3. Object banana
my_scanner = Scanner("192.168.1.1", [80, 443, 22])

# 4. Function call
my_scanner.show_target()


# 1. हमने एक 'Class' (नक्शा) बनाई
class Hacker:
    # यह __init__ एक स्पेशल फंक्शन है, जो हर नए हैकर की डिटेल्स सेट करता है
    def __init__(self, name, OS):
        self.name = name  # हैकर का नाम (Property)
        self.OS = OS      # वह कौन सा OS यूज़ करता है (Property)

    # यह एक 'Method' (Action) है कि हैकर क्या कर सकता है
    def hack_system(self):
        print(f"💥 {self.name} ने {self.OS} का इस्तेमाल करके सिस्टम हैक कर लिया!")


# 2. अब इस नक्शे से हम असली 'Objects' (हैकर) बनाएंगे
hacker1 = Hacker("Cyber_King", "Kali Linux")
hacker2 = Hacker("Phantom", "Arch Linux")

# 3. अब इनसे काम करवाते हैं
hacker1.hack_system()
hacker2.hack_system()


# 1. PEHLE FUNCTION BANAYA (Peeche ka logic)
def check_password(password):
    if len(password) >= 8:
        return "Strong Password! 🔥"
    else:
        return "Weak Password! At least 8 characters chahiye. ❌"

# 2. AB MAIN PROGRAM ME USE KAR RAHE HAIN
user_input = input("Apna password daalo: ")

# Function ko call kiya aur result Variable me store kiya
result = check_password(user_input)

# Final Result print kar diya
print(result)


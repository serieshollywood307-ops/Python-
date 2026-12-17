my_list = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

try:
    user = int(input("Enter the number to check in the list: ").strip())
except ValueError:
    print("Please enter a whole number.")
else:
    if user in my_list:
        print(f"{user} exists in the list.")
    else:
        print(f"{user} is not in the list.")

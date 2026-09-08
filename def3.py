# 1. Function Definition
def check_even_odd(number):
    if number % 2 == 0:
        return "Even Number"
    else:
        return "Odd Number"

# 2. Input ko int() me convert karke bheja
user_num = int(input("Enter the number: "))

# 3. Function Call
a = check_even_odd(user_num)
print(a)


a=int(input("Enter your port number e.g 80/22 :- "))
if a==80:
    print("HTTP")
elif a==22:
    print("SSH")
else:
    print("Unknown port")

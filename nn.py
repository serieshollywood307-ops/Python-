user = input("Enter Your Role in mode Admin/Worker :- ")
password = input("Enter Your Password :- ")

if user == "Admin" and password == "root":
    print("Ok You Are the admin Apka swagat hai:-")
elif user != "Admin" and password == "root2":
    print("ok you are a thread")


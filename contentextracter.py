import os

ab = input("\n Enter the File name you want to extract:- ")

# Pehle check karo file hai bhi ya nahi
if os.path.exists(ab):
    # File ko open karke padho
    with open(ab, 'r') as file:
        data = file.read()
        print("\n--- File ka Data ---\n")
        print(data)
else:
    print("File nahi mili!")

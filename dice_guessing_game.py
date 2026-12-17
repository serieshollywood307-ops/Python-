import random

com=random.randint(1,6)
print("------------/-:Dice Roll Game:- /--------------")
try:


    user_input=int(input("Guess The Number You Want 1-6 lets see who will win:-"))
    if user_input==com:
         print("Chal Bhai Tu jeet Gaya next Khelega")
    else:
         print("Le Bhai Haar Gya khelga bata Bhai:-")
except ValueError:
    print("Mene Number dalne ko kaaha tba yrr tumne to kya kahu ab mein")
except KeyboardInterrupt:
    print("Kahe rok diya yr game:- ")

import random
def play_games():
    number=random.randint(1,10)
    try:
        user_input=int(input("Enter your number btw 1-10:- "))
        if number == user_input:
            print(f" the {user_input} is tge right number")
        elif number!= user_input:
            print(" Galt h fir kro try")
    except  ValueError:
        print(" Number dale letter nhi") 
play_games()

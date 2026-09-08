class Godspower:

#We are making class

    def __init__(self,name,power):
        self.name=name
        self.power=power

#Defining the Powers

    def powers(self):
        print("---------THE GODS  POWER----------\n")
        print(f"The God {self.name} has the power of {self.power}\n")

#Printing the values

name=input("Enter The Gods Name:-")
power=input("Enter Your Gods Power:-")
legend=Godspower(name,power)
legend.powers()

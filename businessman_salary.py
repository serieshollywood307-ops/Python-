class Businessman:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def work(self):
        print(f"The salary of {self.name} is {self.salary} \n")
name=input("Enter Your Name:-")
salary=input("Enter Your Salary:-")
worm= Businessman(name,salary)
worm.work()

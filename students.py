class Students:
    def __init__(self,name,roll_no, marks):
        self.name=name
        self.roll_no=roll_no
        self.marks=marks
    def student_data(self):
        print(f"\n-------------------- Student Data-----------------")
        print(f"Student Name is {self.name}")
        print(f"Roll Number is {self.roll_no}")
        print(f"Student Marks is {self.marks}")
    def check_result(self):
        if self.marks==33 or self.marks<=74 :
            print(f"Student Passed with {self.marks}")
        elif self.marks>=75:
            print("Student Passed with Good Percent")
        else:
            print("fail")
name=input("Enter Your Name:-")
roll_no=int(input("Enter Roll No:-"))
marks=float(input("Enter Your Marks:-"))


student=Students(name,roll_no,marks)
student.student_data()
student.check_result()

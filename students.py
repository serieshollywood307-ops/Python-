class Students:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def student_data(self):
        print("\n-------------------- Student Data -----------------")
        print(f"Student Name: {self.name}")
        print(f"Roll Number: {self.roll_no}")
        print(f"Student Marks: {self.marks:g}")

    def check_result(self):
        if self.marks >= 75:
            print("Student Passed with Good Percent")
        elif self.marks >= 33:
            print(f"Student Passed with {self.marks:g}")
        else:
            print("Student failed")


def main():
    name = input("Enter your name: ").strip()
    try:
        roll_no = int(input("Enter roll number: ").strip())
        marks = float(input("Enter marks (0–100): ").strip())
    except ValueError:
        print("Roll number and marks must be numeric.")
        return
    if not 0 <= marks <= 100:
        print("Marks must be between 0 and 100.")
        return

    student = Students(name, roll_no, marks)
    student.student_data()
    student.check_result()


if __name__ == "__main__":
    main()

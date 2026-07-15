class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def calculate_grade(self):
        if 90 <= self.marks <= 100:
            return "A+"
        elif 80 <= self.marks < 90:
            return "A"
        elif 70 <= self.marks < 80:
            return "B"
        elif 60 <= self.marks < 70:
            return "C"
        elif 40 <= self.marks < 60:
            return "D"
        else:
            return "Fail"

    def show_details(self):
        print("\n---------------------------------")
        print(f" Roll Number : {self.roll_no}")
        print(f" Name        : {self.name}")
        print(f" Marks       : {self.marks}")
        print(f" Grade       : {self.calculate_grade()}")
        print("---------------------------------\n")

    

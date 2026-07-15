from student import Student

class StudentManagementSystem:
    def __init__(self):
        self.students = []
    def add_student(self):
        roll_no = int(input("Enter Roll Number: "))
        for s in self.students:
            if s.roll_no == roll_no:
                print("Error: Roll Number must be unique.")
                return
        name = input("Enter Name: ")
        marks = int(input("Enter Marks: "))
        if marks < 0 or marks > 100:
            print("Error: Marks should be between 0 and 100.")
            return
        self.students.append(Student(roll_no, name, marks))
        print("Student Added Successfully.")
    def view_students(self):
        if not self.students:
            print("No student records found.")
        else:
            for s in self.students:
                s.show_details()
    def search_student(self):
        roll_no = int(input("Enter Roll Number to Search: "))
        for s in self.students:
            if s.roll_no == roll_no:
                s.show_details()
                return
        print("Student Not Found.")
    def update_marks(self):
        roll_no = int(input("Enter Roll Number to Update Marks: "))
        for s in self.students:
            if s.roll_no == roll_no:
                new_marks = int(input("Enter New Marks: "))
                if 0 <= new_marks <= 100:
                    s.marks = new_marks
                    print("Marks Updated Successfully.")
                else:
                    print("Error: Marks should be between 0 and 100.")
                return
        print("Student Not Found.")
    def delete_student(self):
        roll_no = int(input("Enter Roll Number to Delete: "))
        for s in self.students:
            if s.roll_no == roll_no:
                self.students.remove(s)
                print("Student Deleted Successfully.")
                return
        print("Student Not Found.")
    def show_topper(self):
        if not self.students:
            print("No student records found.")
            return
        topper = max(self.students, key=lambda s: s.marks)
        print("Topper Details:")
        topper.show_details()

    def run(self):
        while True:
            print("\n==============================")
            print(" Student Management System")
            print("==============================")
            print("1. Add Student")
            print("2. View Students")
            print("3. Search Student")
            print("4. Update Marks")
            print("5. Delete Student")
            print("6. Show Topper")
            print("7. Exit")
            choice = input("Enter choice: ")
            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.view_students()
            elif choice == "3":
                self.search_student()
            elif choice == "4":
                self.update_marks()
            elif choice == "5":
                self.delete_student()
            elif choice == "6":
                self.show_topper()
            elif choice == "7":
                print("Exit")
                break
            else:
                print("Invalid Choice.")


if __name__ == "__main__":
    system = StudentManagementSystem()
    system.run()

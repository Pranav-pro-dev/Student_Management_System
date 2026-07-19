import json
import os


class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "Student_id": self.student_id,
            "Name": self.name,
            "Grade": self.grade
        }


class Manager:
    FILE_NAME = "students.json"

    def __init__(self):
        self.students = []
        self.load_student()

    def load_student(self):
        if os.path.exists(self.FILE_NAME):
            with open(self.FILE_NAME, "r") as file:
                try:
                    self.students = json.load(file)
                except json.JSONDecodeError:
                    self.students = []

    def save_students(self):
        with open(self.FILE_NAME, "w") as file:
            json.dump(self.students, file, indent=4)

    def Add_Student(self):
        try:
            student_id = int(input("Enter The ID: "))
        except ValueError:
            print("Please enter a numeric ID!")
            return

        for student in self.students:
            if student["Student_id"] == student_id:
                print("This ID Already Exists...")
                return

        stud_name = input("Enter the Name: ")

        while True:
            try:
                stud_grade = float(input("Enter the Grade: "))
                break
            except ValueError:
                print("Please enter a numeric grade!")

        student = Student(student_id, stud_name, stud_grade)
        self.students.append(student.to_dict())
        self.save_students()
        print("Student Added Successfully...")

    def Update_Student(self):
        try:
            student_id = int(input("Enter the ID to Update: "))
        except ValueError:
            print("Please enter a numeric ID!")
            return

        for student in self.students:
            if student["Student_id"] == student_id:
                print(f"Current Name: {student['Name']}, Current Grade: {student['Grade']}")
                
                new_name = input("Enter New Name (Leave blank to keep current): ")
                if new_name.strip():
                    student["Name"] = new_name

                while True:
                    new_grade_str = input("Enter New Grade (Leave blank to keep current): ")
                    if not new_grade_str.strip():
                        break
                    try:
                        student["Grade"] = float(new_grade_str)
                        break
                    except ValueError:
                        print("Please enter a numeric grade!")

                self.save_students()
                print("Student Updated Successfully...")
                return

        print("Student Not Found!")

    def Delete_Student(self):
        try:
            student_id = int(input("Enter the ID: "))
        except ValueError:
            print("Please enter a numeric ID!")
            return

        for stud in self.students:
            if stud["Student_id"] == student_id:
                self.students.remove(stud)
                self.save_students()
                print("Student Deleted Successfully...")
                return

        print("Student Not Found!")

    def View_Student(self):
        if not self.students:
            print("No student records found inside the registry.")
            return

        print("\n--- Student Directory ---")
        for student in self.students:
            print(f"ID: {student['Student_id']} | Name: {student['Name']} | Grade: {student['Grade']}")

    def Search_Student(self):
        try:
            student_id = int(input("Enter the ID to Search: "))
        except ValueError:
            print("Please enter a numeric ID!")
            return

        for student in self.students:
            if student["Student_id"] == student_id:
                print("\n--- Match Found ---")
                print(f"ID: {student['Student_id']}")
                print(f"Name: {student['Name']}")
                print(f"Grade: {student['Grade']}")
                return

        print("Student Not Found!")


def main():
    manager = Manager()

    while True:
        print("\nStudent Management System")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. View Student")
        print("5. Search Student")
        print("6. Exit")

        try:
            choice = int(input("Enter Your Choice: "))
        except ValueError:
            print("Invalid input! Please select a choice from 1 to 6.")
            continue

        if choice == 1:
            manager.Add_Student()
        elif choice == 2:
            manager.Update_Student()
        elif choice == 3:
            manager.Delete_Student()
        elif choice == 4:
            manager.View_Student()
        elif choice == 5:
            manager.Search_Student()
        elif choice == 6:
            print("Thank You!")
            break
        else:
            print("Invalid Choice...")


if __name__ == "__main__":
    main()

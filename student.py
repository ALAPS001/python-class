from turtle import st


class Student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def display(self):
        print(f"my name is {self.name}")
        print(f"my age is {self.age}")
        print(f"my coures is {self.course}")
students = []
#ADD STUDENT FUNCTION
def add_student():
    name = input("Enter student name: ")

    try:
        age = int(input("Enter student age: "))
        if age < 0:
            print("Age must be greater than 0")
            return
    except ValueError:
        print("Age must be a number")
        return

    course = input("Enter student course: ")
    student = Student(name, age, course)
    students.append(student)

#VIEWING STUDENTS
def view_student():
    if len(students) == 0:
        print("No student found")
        return
    for index, student in enumerate(students, start=1):
        print(f"\n student {index}")
        student.display()

#SEARCH STUDENT
def search_student():
    name = input("Enter student name: ")

    for student in students:
        if student.name.lower() == name.lower():
            student.display()
            return
        print("Student not found")

#MENU
def show_menu():
    print("\n=============================================")
    print("STUDENT MANAGEMENT SYSYTEM")
    print("\n=============================================")

    print("1. Add student")
    print("2. View student")
    print("3. Search student")
    print("4. Exit")

while True:
    show_menu()

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        print("Goodbye")
        break
    else:
        print("Invalid choice")
class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks


students = []


def add_student():
    name = input("Enter Name: ")
    roll = input("Enter Roll No: ")
    marks = input("Enter Marks: ")
    
    s = Student(name, roll, marks)
    students.append(s)
    print("Student added successfully!")


def display_students():
    if not students:
        print("No students found")
    else:
        for s in students:
            print("Name:", s.name, "| Roll:", s.roll, "| Marks:", s.marks)


def search_student():
    roll = input("Enter Roll No to search: ")
    found = False
    
    for s in students:
        if s.roll == roll:
            print("Student Found:")
            print("Name:", s.name, "| Roll:", s.roll, "| Marks:", s.marks)
            found = True
            break
    
    if not found:
        print("Student not found")


while True:
    print("\n1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Exit")
    
    choice = input("Enter choice: ")
    
    if choice == '1':
        add_student()
    elif choice == '2':
        display_students()
    elif choice == '3':
        search_student()
    elif choice == '4':
        print("Exiting program")
        break
    else:
        print("Invalid choice")
        
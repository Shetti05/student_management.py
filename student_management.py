import os

FILE_NAME = "students.txt"


class Student:
    def __init__(self, sid, name, age, course, marks):
        self.sid = sid
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    def to_file(self):
        return f"{self.sid},{self.name},{self.age},{self.course},{self.marks}\n"

    @staticmethod
    def from_file(line):
        sid, name, age, course, marks = line.strip().split(",")
        return Student(int(sid), name, int(age), course, float(marks))

    def __str__(self):
        return (
            f"ID: {self.sid} | Name: {self.name} | Age: {self.age} | "
            f"Course: {self.course} | Marks: {self.marks}"
        )


def read_students():
    students = []
    if not os.path.exists(FILE_NAME):
        return students

    with open(FILE_NAME, "r") as file:
        for line in file:
            students.append(Student.from_file(line))
    return students


def write_students(students):
    with open(FILE_NAME, "w") as file:
        for s in students:
            file.write(s.to_file())


def add_student():
    sid = int(input("Enter ID: "))
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")
    marks = float(input("Enter Marks: "))

    student = Student(sid, name, age, course, marks)
    with open(FILE_NAME, "a") as file:
        file.write(student.to_file())

    print("✅ Student added successfully!")


def view_students():
    students = read_students()
    if not students:
        print("No student records found.")
        return
    for s in students:
        print(s)


def search_student():
    sid = int(input("Enter Student ID to search: "))
    for s in read_students():
        if s.sid == sid:
            print(s)
            return
    print("❌ Student not found.")


def update_student():
    sid = int(input("Enter Student ID to update: "))
    students = read_students()
    found = False

    for i, s in enumerate(students):
        if s.sid == sid:
            name = input("Enter New Name: ")
            age = int(input("Enter New Age: "))
            course = input("Enter New Course: ")
            marks = float(input("Enter New Marks: "))
            students[i] = Student(sid, name, age, course, marks)
            found = True
            break

    write_students(students)
    print("✅ Student updated!" if found else "❌ Student not found.")


def delete_student():
    sid = int(input("Enter Student ID to delete: "))
    students = read_students()
    new_students = [s for s in students if s.sid != sid]

    write_students(new_students)
    print("✅ Student deleted!" if len(new_students) != len(students) else "❌ Student not found.")


def main():
    while True:
        print("WELL COMETO STUDENT MANAGEMENT SYSTEM ")
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("11. Add Student")
        print("22. View All Students")
        print("33. Search Student")
        print("44. Update Student")
        print("55. Delete Student")
        print("66. Exit")

        choice = input("Enter  your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "10":
            print("Exiting program...")
            break
        else:
            print("❌ Invalid choice!")


if __name__ == "__main__":
    main()

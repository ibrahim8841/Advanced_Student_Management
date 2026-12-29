
from student import get_valid_age, get_valid_gpa, get_valid_name, get_valid_department
from database import create_table, add_student, view_students, search_student, update_student, delete_student, get_statistics
create_table()

print("Database and student table created successfully!")


def add_student_menu():
    print("\n--- Add New Student ---")

    name = get_valid_name()
    age = get_valid_age()
    department = get_valid_department()
    gpa = get_valid_gpa()

    add_student(name, age, department, gpa)


def view_students_menu():
    print("\n--- All Students ---")

    students = view_students()

    if not students:
        print("No students found.")
    else:
        for student in students:
            print("\n========== STUDENT RECORD ==========")
            print("ID         :", student[0])
            print("Name       :", student[1])
            print("Age        :", student[2])
            print("Department :", student[3])
            print("GPA        :", student[4])
            print("====================================")

def search_student_menu():
    print("\n--- Search Student ---")

    student_id = int(input("Enter student ID: "))

    student = search_student(student_id)

    if student:
        print("Student found!")
        print(student)
    else:
        print("Student not found.")


def update_student_menu():
    print("\n--- Update Student ---")

    student_id = int(input("Enter student ID to update: "))

    student = search_student(student_id)

    if student:
        print("Current student:", student)

        name = get_valid_name()
        age = get_valid_age()
        department = get_valid_department()
        gpa = get_valid_gpa()

        result = update_student(
            student_id, name, age, department, gpa
        )

        if result:
            print("Student updated successfully!")
        else:
            print("Student was not updated.")
    else:
        print("Student not found.")

def delete_student_menu():
    print("\n--- Delete Student ---")

    student_id = int(input("Enter student ID to delete: "))

    student = search_student(student_id)

    if student:
        print("Student found:", student)

        confirm = input("Are you sure you want to delete? (yes/no): ")

        if confirm.lower() == "yes":
            result = delete_student(student_id)

            if result:
                print("Student deleted successfully!")
            else:
                print("Student could not be deleted.")
        else:
            print("Deletion cancelled.")
    else:
        print("Student not found.")
def statistics_menu():
    print("\n--- Student Statistics ---")

    total, average, highest, lowest = get_statistics()

    print("Total Students:", total)
    print("Average GPA:", round(average, 2) if average is not None else 0)
    print("Highest GPA:", highest if highest is not None else 0)
    print("Lowest GPA:", lowest if lowest is not None else 0)

def main_menu():
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Student Statistics")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student_menu()

        elif choice == "2":
            view_students_menu()

        elif choice == "3":
            search_student_menu()

        elif choice == "4":
            update_student_menu()

        elif choice == "5":
            delete_student_menu()

        elif choice == "6":
             statistics_menu()
        elif choice == "7":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice. Please try again.")
            
            
main_menu()        
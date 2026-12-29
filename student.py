
def get_valid_age():
    while True:
        try:
            age = int(input("Enter student age: "))

            if age <= 0:
                print("Age must be greater than zero.")
            else:
                return age

        except ValueError:
            print("Please enter a valid whole number.")


def get_valid_gpa():
    while True:
        try:
            gpa_input = input("Enter student GPA: ")
            gpa = float(gpa_input.replace(",", "."))

            if gpa < 0 or gpa > 4:
                print("GPA must be between 0 and 4.")
            else:
                return gpa

        except ValueError:
            print("Please enter a valid GPA, such as 3.6.")
def get_valid_name():
    while True:
        name = input("Enter student name: ").strip()

        if name:
            return name
        else:
            print("Name cannot be empty.")


def get_valid_department():
    while True:
        department = input("Enter department: ").strip()

        if department:
            return department
        else:
            print("Department cannot be empty.")
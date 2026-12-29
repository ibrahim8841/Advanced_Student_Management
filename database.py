
import sqlite3

def connect_db():
    connection = sqlite3.connect("students.db")
    return connection

def create_table():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            department TEXT NOT NULL,
            gpa REAL NOT NULL
        )
    """)

    connection.commit()
    connection.close()

def add_student(name, age, department, gpa):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO students (name, age, department, gpa)
        VALUES (?, ?, ?, ?)
    """, (name, age, department, gpa))

    connection.commit()
    connection.close()

    print("Student added successfully!")

def view_students():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    connection.close()

    return students


def search_student(student_id):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    connection.close()

    return student

def update_student(student_id, name, age, department, gpa):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE students
        SET name = ?, age = ?, department = ?, gpa = ?
        WHERE id = ?
    """, (name, age, department, gpa, student_id))

    connection.commit()

    updated = cursor.rowcount

    connection.close()

    return updated

def delete_student(student_id):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    connection.commit()

    deleted = cursor.rowcount

    connection.close()

    return deleted
def get_statistics():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*), AVG(gpa), MAX(gpa), MIN(gpa)
        FROM students
    """)

    statistics = cursor.fetchone()

    connection.close()

    return statistics
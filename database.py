
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("students.db")


def connect_db():
    return sqlite3.connect(DB_PATH)


def create_table():
    with connect_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                student_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                course TEXT NOT NULL
            )
        """)


def add_student(student_id, name, course):
    with connect_db() as conn:
        conn.execute(
            "INSERT INTO students VALUES (?, ?, ?)",
            (student_id, name, course)
        )


def view_students():
    with connect_db() as conn:
        cursor = conn.execute("SELECT * FROM students")
        return cursor.fetchall()


def search_student(student_id):
    with connect_db() as conn:
        cursor = conn.execute(
            "SELECT * FROM students WHERE student_id = ?",
            (student_id,)
        )
        return cursor.fetchone()


def update_student(student_id, name, course):
    with connect_db() as conn:
        cursor = conn.execute(
            "UPDATE students SET name=?, course=? WHERE student_id=?",
            (name, course, student_id)
        )
        return cursor.rowcount


def delete_student(student_id):
    with connect_db() as conn:
        cursor = conn.execute(
            "DELETE FROM students WHERE student_id=?",
            (student_id,)
        )
        return cursor.rowcount


if __name__ == "__main__":
    create_table()
    print("Existing students:")
    print(view_students())

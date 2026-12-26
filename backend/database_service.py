import sqlite3
from pathlib import Path
from contextlib import contextmanager


# Database Path
BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "database" / "intelligence.db"


# Database Connection - Read Only
@contextmanager
def get_connection():

    if not DB_PATH.exists():
        raise FileNotFoundError("Database file not found")

    connection = sqlite3.connect(
        f"{DB_PATH.as_uri()}?mode=ro",
        uri=True
    )

    connection.row_factory = sqlite3.Row

    try:
        yield connection

    finally:
        connection.close()


# Database Connection - Write
@contextmanager
def get_write_connection():

    if not DB_PATH.exists():
        raise FileNotFoundError("Database file not found")

    connection = sqlite3.connect(DB_PATH)

    connection.row_factory = sqlite3.Row

    try:
        yield connection

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


# Get All Students
def get_all_students():

    with get_connection() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, name, department, grade
            FROM students
            ORDER BY id
        """)

        students = cursor.fetchall()

        return [dict(student) for student in students]


# Add New Student
def add_new_student(name, department, grade=None):

    name = name.strip()
    department = department.strip()

    if not name:
        raise ValueError("اسم الطالب مطلوب")

    if not department:
        raise ValueError("القسم مطلوب")

    with get_write_connection() as connection:

        cursor = connection.cursor()

        try:

            cursor.execute("""
                INSERT INTO students (name, department, grade)
                VALUES (?, ?, ?)
            """, (name, department, grade))

            student_id = cursor.lastrowid

            cursor.execute("""
                SELECT id, name, department, grade
                FROM students
                WHERE id = ?
            """, (student_id,))

            student = cursor.fetchone()

            return dict(student)

        except sqlite3.IntegrityError:

            raise ValueError("هذا الطالب مسجل مسبقاً")


# Get All Courses
def get_all_courses():

    with get_connection() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, course_name, hours
            FROM courses
            ORDER BY id
        """)

        courses = cursor.fetchall()

        return [dict(course) for course in courses]


# Get Database Summary
def get_database_summary():

    with get_connection() as connection:

        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM students")
        students_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM courses")
        courses_count = cursor.fetchone()[0]

        return {
            "database": "intelligence.db",
            "total_students": students_count,
            "total_courses": courses_count
        }


# Get Allowed Tables
def get_allowed_tables():

    return [
        "students",
        "courses"
    ]
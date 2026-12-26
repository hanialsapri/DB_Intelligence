import sqlite3
from pathlib import Path
from contextlib import closing


# 1. Database Configuration
DB_PATH = Path(__file__).resolve().parent / "intelligence.db"


# 2. Database Connection
def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


# 3. Create Database Tables
def create_tables():

    with closing(get_connection()) as connection:
        with connection:

            cursor = connection.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    department TEXT NOT NULL,
                    grade REAL
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS courses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    course_name TEXT NOT NULL,
                    hours INTEGER
                )
            """)

            # Remove Old Duplicate Students
            cursor.execute("""
                DELETE FROM students
                WHERE id NOT IN (
                    SELECT MIN(id)
                    FROM students
                    GROUP BY TRIM(name)
                )
            """)

            print("Old duplicate students removed:", cursor.rowcount)

            # Prevent Duplicate Student Names
            cursor.execute("""
                CREATE UNIQUE INDEX IF NOT EXISTS
                idx_students_name_unique
                ON students(TRIM(name))
            """)

    print("Database tables created successfully!")


# 4. Insert Sample Data
def insert_sample_data():

    with closing(get_connection()) as connection:
        with connection:

            cursor = connection.cursor()

            # Student 1
            cursor.execute("""
                INSERT INTO students (name, department, grade)
                SELECT ?, ?, ?
                WHERE NOT EXISTS (
                    SELECT 1 FROM students
                    WHERE TRIM(name) = TRIM(?)
                )
            """, (
                "هاني حسن الصبري",
                "تقنية المعلومات",
                90,
                "هاني حسن الصبري"
            ))

            # Student 2
            cursor.execute("""
                INSERT INTO students (name, department, grade)
                SELECT ?, ?, ?
                WHERE NOT EXISTS (
                    SELECT 1 FROM students
                    WHERE TRIM(name) = TRIM(?)
                )
            """, (
                "محمد علي",
                "علوم الحاسوب",
                85,
                "محمد علي"
            ))

            # Course 1
            cursor.execute("""
                INSERT INTO courses (course_name, hours)
                SELECT ?, ?
                WHERE NOT EXISTS (
                    SELECT 1 FROM courses
                    WHERE TRIM(course_name) = TRIM(?)
                )
            """, (
                "قواعد البيانات",
                3,
                "قواعد البيانات"
            ))

            # Course 2
            cursor.execute("""
                INSERT INTO courses (course_name, hours)
                SELECT ?, ?
                WHERE NOT EXISTS (
                    SELECT 1 FROM courses
                    WHERE TRIM(course_name) = TRIM(?)
                )
            """, (
                "الذكاء الاصطناعي",
                4,
                "الذكاء الاصطناعي"
            ))

    print("Sample data inserted successfully!")


# 5. Add New Student
def add_student(name, department, grade=None):

    name = name.strip()
    department = department.strip()

    if not name:
        raise ValueError("اسم الطالب مطلوب")

    if not department:
        raise ValueError("القسم مطلوب")

    with closing(get_connection()) as connection:
        with connection:

            cursor = connection.cursor()

            try:
                cursor.execute("""
                    INSERT INTO students (name, department, grade)
                    VALUES (?, ?, ?)
                """, (name, department, grade))

                student_id = cursor.lastrowid

                cursor.execute("""
                    SELECT * FROM students WHERE id = ?
                """, (student_id,))

                student = cursor.fetchone()

                return dict(student)

            except sqlite3.IntegrityError:
                raise ValueError("هذا الطالب مسجل مسبقاً")


# 6. Initialize Database
def initialize_database():

    create_tables()
    insert_sample_data()

    print("\nDatabase initialized successfully!")


# 7. Read Database Data
def read_data():

    with closing(get_connection()) as connection:

        cursor = connection.cursor()

        cursor.execute("SELECT * FROM students ORDER BY id")
        students = cursor.fetchall()

        print("\n========== STUDENTS TABLE ==========")

        for student in students:
            print(dict(student))

        print("\nTotal Students:", len(students))

        cursor.execute("SELECT * FROM courses ORDER BY id")
        courses = cursor.fetchall()

        print("\n========== COURSES TABLE ==========")

        for course in courses:
            print(dict(course))

        print("\nTotal Courses:", len(courses))


# 8. Test Duplicate Protection
def test_duplicate_protection():

    with closing(get_connection()) as connection:

        cursor = connection.cursor()

        try:

            cursor.execute("SAVEPOINT duplicate_test")

            cursor.execute("""
                INSERT INTO students (name, department, grade)
                VALUES (?, ?, ?)
            """, (
                "هاني حسن الصبري",
                "تقنية المعلومات",
                90
            ))

            cursor.execute("ROLLBACK TO duplicate_test")
            cursor.execute("RELEASE duplicate_test")

            print("\nWarning: Duplicate protection is not working!")

        except sqlite3.IntegrityError:

            cursor.execute("ROLLBACK TO duplicate_test")
            cursor.execute("RELEASE duplicate_test")

            print("\nDuplicate protection is working!")


# 9. Main Execution
if __name__ == "__main__":

    initialize_database()

    test_duplicate_protection()

    read_data()
"""
=========================================
Face Recognition Attendance System
Database Module
=========================================
"""

import sqlite3
from datetime import datetime

from config import DATABASE_PATH


class Database:

    def __init__(self):

        self.connection = sqlite3.connect(
            DATABASE_PATH,
            check_same_thread=False
        )

        self.cursor = self.connection.cursor()

        self.create_tables()

    # ==================================================

    def create_tables(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS students(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            roll TEXT UNIQUE NOT NULL,

            class_name TEXT NOT NULL,

            section TEXT NOT NULL,

            image_count INTEGER DEFAULT 0,

            registered_on TEXT

        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            roll TEXT,

            name TEXT,

            class_name TEXT,

            section TEXT,

            date TEXT,

            time TEXT,

            status TEXT

        )
        """)

        self.connection.commit()

    # ==================================================
    # STUDENTS
    # ==================================================

    def add_student(
        self,
        name,
        roll,
        class_name,
        section,
        image_count
    ):

        self.cursor.execute("""
        INSERT INTO students(

            name,
            roll,
            class_name,
            section,
            image_count,
            registered_on

        )

        VALUES(?,?,?,?,?,?)

        """,

        (

            name,

            roll,

            class_name,

            section,

            image_count,

            datetime.now().strftime(
                "%d-%m-%Y %H:%M"
            )

        )

        )

        self.connection.commit()

    # ==================================================

    def get_student_by_roll(
        self,
        roll
    ):

        self.cursor.execute(

            "SELECT * FROM students WHERE roll=?",

            (roll,)

        )

        return self.cursor.fetchone()

    # ==================================================

    def get_all_students(self):

        self.cursor.execute(

            "SELECT * FROM students ORDER BY roll"

        )

        return self.cursor.fetchall()

    # ==================================================

    def delete_student(
        self,
        roll
    ):

        self.cursor.execute(

            "DELETE FROM students WHERE roll=?",

            (roll,)

        )

        self.connection.commit()

    # ==================================================

    def update_student(
        self,
        name,
        roll,
        class_name,
        section
    ):

        self.cursor.execute("""

        UPDATE students

        SET

        name=?,

        class_name=?,

        section=?

        WHERE roll=?

        """,

        (

            name,

            class_name,

            section,

            roll

        )

        )

        self.connection.commit()

    # ==================================================

    def total_students(self):

        self.cursor.execute(

            "SELECT COUNT(*) FROM students"

        )

        return self.cursor.fetchone()[0]

    # ==================================================
    # ATTENDANCE
    # ==================================================

    def mark_attendance(

        self,

        roll,

        name,

        class_name,

        section,

        status="Present"

    ):

        today = datetime.now().strftime("%d-%m-%Y")

        self.cursor.execute("""

        SELECT *

        FROM attendance

        WHERE

        roll=?

        AND date=?

        """,

        (

            roll,

            today

        )

        )

        if self.cursor.fetchone():

            return False

        self.cursor.execute("""

        INSERT INTO attendance(

        roll,

        name,

        class_name,

        section,

        date,

        time,

        status

        )

        VALUES(?,?,?,?,?,?,?)

        """,

        (

            roll,

            name,

            class_name,

            section,

            today,

            datetime.now().strftime("%I:%M:%S %p"),

            status

        )

        )

        self.connection.commit()

        return True

    # ==================================================

    def get_today_attendance(self):

        today = datetime.now().strftime("%d-%m-%Y")

        self.cursor.execute("""

        SELECT *

        FROM attendance

        WHERE date=?

        """,

        (

            today,

        )

        )

        return self.cursor.fetchall()

    # ==================================================

    def get_all_attendance(self):

        self.cursor.execute("""

        SELECT *

        FROM attendance

        ORDER BY id DESC

        """)

        return self.cursor.fetchall()

    # ==================================================

    def close(self):

        self.connection.close()


db = Database()
import sqlite3
from pathlib import Path

# Create the database file inside the database folder
DB_PATH = Path(__file__).parent / "knowledge_map.db"


# Connect to the database
def get_connection():
    connection = sqlite3.connect(DB_PATH)
    return connection


# Create all required tables
def create_tables():

    connection = get_connection()
    cursor = connection.cursor()

    # Student details
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            student_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT NOT NULL
        )
    """)

    # Quiz results
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quiz_attempts (
            attempt_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER,
            subject TEXT,
            score INTEGER,
            total_questions INTEGER,
            percentage REAL,
            taken_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (student_id) REFERENCES students(student_id)
        )
    """)

    # Topic-wise performance
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS topic_performance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            attempt_id INTEGER,
            topic TEXT,
            result TEXT,
            FOREIGN KEY (attempt_id) REFERENCES quiz_attempts(attempt_id)
        )
    """)

    connection.commit()
    connection.close()


# Save student details
# Save student details
def add_student(student_name):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT student_id FROM students WHERE student_name = ?",
        (student_name,)
    )

    student = cursor.fetchone()

    if student:
        student_id = student[0]

    else:
        cursor.execute(
            "INSERT INTO students (student_name) VALUES (?)",
            (student_name,)
        )

        connection.commit()
        student_id = cursor.lastrowid

    connection.close()

    return student_id
# Save quiz results and topic-wise performance
def save_quiz_result(student_id, subject, score, total_questions, percentage, topic_results):

    connection = get_connection()
    cursor = connection.cursor()

    # Save the quiz attempt
    cursor.execute("""
        INSERT INTO quiz_attempts
        (student_id, subject, score, total_questions, percentage)
        VALUES (?, ?, ?, ?, ?)
    """, (student_id, subject, score, total_questions, percentage))

    attempt_id = cursor.lastrowid

    # Save each topic's performance
    for topic, result in topic_results.items():

        cursor.execute("""
            INSERT INTO topic_performance
            (attempt_id, topic, result)
            VALUES (?, ?, ?)
        """, (attempt_id, topic, result))

    connection.commit()
    connection.close()

    return attempt_id
# Get student quiz progress
def get_student_progress(student_name):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            quiz_attempts.attempt_id,
            quiz_attempts.subject,
            quiz_attempts.score,
            quiz_attempts.total_questions,
            quiz_attempts.percentage,
            quiz_attempts.taken_at
        FROM quiz_attempts
        JOIN students
        ON quiz_attempts.student_id = students.student_id
        WHERE students.student_name = ?
        ORDER BY quiz_attempts.taken_at DESC
    """, (student_name,))

    attempts = cursor.fetchall()

    progress = []

    for attempt in attempts:

        cursor.execute("""
            SELECT topic, result
            FROM topic_performance
            WHERE attempt_id = ?
        """, (attempt[0],))

        topics = cursor.fetchall()

        progress.append({
            "attempt": attempt,
            "topics": topics
        })

    connection.close()

    return progress

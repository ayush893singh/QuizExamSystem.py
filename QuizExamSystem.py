
import sqlite3
import random
import time
from datetime import datetime


# ==========================================
# CONFIGURATION
# ==========================================

DB_NAME = "quiz_results.db"
QUIZ_TIME = 60
PASS_PERCENTAGE = 40


# ==========================================
# QUIZ QUESTIONS
# ==========================================

QUESTIONS = [
    {
        "question": "Which language is used for Python development?",
        "options": ["Java", "Python", "C++", "HTML"],
        "answer": "Python"
    },
    {
        "question": "Which keyword is used to define a function?",
        "options": ["function", "define", "def", "fun"],
        "answer": "def"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["String", "Integer", "Boolean", "Float"],
        "answer": "Boolean"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["//", "#", "/*", "--"],
        "answer": "#"
    },
    {
        "question": "Which function displays output in Python?",
        "options": ["input()", "print()", "show()", "display()"],
        "answer": "print()"
    },
    {
        "question": "Which collection stores key-value pairs?",
        "options": ["List", "Tuple", "Dictionary", "Set"],
        "answer": "Dictionary"
    },
    {
        "question": "Which operator is used for exponentiation?",
        "options": ["^", "**", "//", "%"],
        "answer": "**"
    },
    {
        "question": "Which keyword is used for loops?",
        "options": ["repeat", "loop", "for", "iterate"],
        "answer": "for"
    },
    {
        "question": "Which method converts text to lowercase?",
        "options": ["lower()", "small()", "down()", "case()"],
        "answer": "lower()"
    },
    {
        "question": "Which module is used for random numbers?",
        "options": ["math", "random", "time", "os"],
        "answer": "random"
    }
]


# ==========================================
# DATABASE MANAGEMENT
# ==========================================

def get_connection():
    return sqlite3.connect(DB_NAME)


def create_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT NOT NULL,
                score INTEGER NOT NULL,
                total INTEGER NOT NULL,
                percentage REAL NOT NULL,
                status TEXT NOT NULL,
                exam_date TEXT NOT NULL
            )
        """)


def save_result(name, score, total, percentage, status):
    date = datetime.now().strftime("%d-%m-%Y %H:%M")

    with get_connection() as conn:
        conn.execute("""
            INSERT INTO results
            (student_name, score, total, percentage, status, exam_date)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (name, score, total, percentage, status, date))


# ==========================================
# DISPLAY FUNCTIONS
# ==========================================

def show_header():
    print("\n" + "=" * 45)
    print("           PYTHON QUIZ EXAM SYSTEM")
    print("=" * 45)


def show_questions(question, number, total):
    print(f"\nQuestion {number}/{total}")
    print("-" * 40)
    print(question["question"])

    for index, option in enumerate(question["options"], 1):
        print(f"{index}. {option}")


# ==========================================
# QUIZ ENGINE
# ==========================================

def start_quiz():
    name = input("\nEnter student name: ").strip()

    if not name:
        print("Student name cannot be empty.")
        return

    questions = random.sample(QUESTIONS, len(QUESTIONS))
    score = 0
    total = len(questions)

    print("\nExam is starting!")
    print(f"Total Questions: {total}")
    print(f"Time Limit: {QUIZ_TIME} seconds")
    input("\nPress Enter to begin...")

    start_time = time.monotonic()

    for number, question in enumerate(questions, 1):

        elapsed = time.monotonic() - start_time
        remaining = QUIZ_TIME - int(elapsed)

        if remaining <= 0:
            print("\nTime is over!")
            break

        show_questions(question, number, total)
        print(f"Time Remaining: {remaining} seconds")

        answer = input("Enter option number: ").strip()

        elapsed = time.monotonic() - start_time

        if elapsed >= QUIZ_TIME:
            print("\nTime is over!")
            break

        if answer.isdigit():
            selected = int(answer)

            if 1 <= selected <= len(question["options"]):
                if question["options"][selected - 1] == question["answer"]:
                    print("Correct answer!")
                    score += 1
                else:
                    print("Wrong answer!")
            else:
                print("Invalid option!")
        else:
            print("Invalid input!")

    show_result(name, score, total)


# ==========================================
# RESULT MANAGEMENT
# ==========================================

def show_result(name, score, total):
    percentage = (score / total) * 100
    status = "PASS" if percentage >= PASS_PERCENTAGE else "FAIL"

    save_result(name, score, total, percentage, status)

    print("\n" + "=" * 45)
    print("                EXAM RESULT")
    print("=" * 45)

    print("Student Name :", name)
    print("Total Marks  :", total)
    print("Obtained     :", score)
    print(f"Percentage   : {percentage:.2f}%")
    print("Result       :", status)

    print("=" * 45)


# ==========================================
# EXAM HISTORY
# ==========================================

def view_history():
    with get_connection() as conn:
        results = conn.execute("""
            SELECT * FROM results
            ORDER BY id DESC
        """).fetchall()

    if not results:
        print("\nNo exam history found.")
        return

    print("\n========== EXAM HISTORY ==========")

    for result in results:
        print(f"\nID         : {result[0]}")
        print(f"Name       : {result[1]}")
        print(f"Score      : {result[2]}/{result[3]}")
        print(f"Percentage : {result[4]:.2f}%")
        print(f"Status     : {result[5]}")
        print(f"Date       : {result[6]}")
        print("-" * 35)


# ==========================================
# LEADERBOARD
# ==========================================

def show_leaderboard():
    with get_connection() as conn:
        results = conn.execute("""
            SELECT student_name, MAX(percentage), exam_date
            FROM results
            GROUP BY student_name
            ORDER BY MAX(percentage) DESC
            LIMIT 10
        """).fetchall()

    if not results:
        print("\nNo leaderboard data available.")
        return

    print("\n========== TOP 10 LEADERBOARD ==========")

    for rank, result in enumerate(results, 1):
        print(
            f"{rank}. {result[0]} | "
            f"{result[1]:.2f}% | {result[2]}"
        )


# ==========================================
# MAIN MENU
# ==========================================

def show_menu():
    print("\n1. Start New Exam")
    print("2. View Exam History")
    print("3. View Leaderboard")
    print("4. Exit")
    print("-" * 45)


def main():
    create_database()
    show_header()

    while True:
        show_menu()
        choice = input("Choose option: ").strip()

        if choice == "1":
            start_quiz()

        elif choice == "2":
            view_history()

        elif choice == "3":
            show_leaderboard()

        elif choice == "4":
            print("\nThank you for using Quiz Exam System!")
            break

        else:
            print("Invalid choice. Select 1 to 4.")


# ==========================================
# PROGRAM START
# ==========================================

if __name__ == "__main__":
    main()

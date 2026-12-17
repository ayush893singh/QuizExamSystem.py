# Python Quiz Exam System

A console-based Python application that allows students to take multiple-choice quizzes, calculate scores, and track their examination performance.

# Features

- Student Registration: Enter student name before starting an exam.
- Multiple Choice Questions: Answer Python-related MCQs.
- Random Questions: Questions appear in random order.
- Time Limit: Complete the examination within 60 seconds.
- Automatic Evaluation: Answers are checked automatically.
- Result Calculation: Calculate obtained marks and percentage.
- Pass/Fail Status: Automatically determine examination results.
- Exam History: Store and view previous examination results.
- Leaderboard: Display top student scores.

# Technologies Used

- Python 3
- SQLite3
- Random Module
- Time Module
- Datetime Module

# Requirements

- Python 3.x
- No external libraries required.

# Project Structure

python-quiz-exam-system/
│
├── QuizExamSystem.py
├── quiz_results.db
└── README.md

# How to Run

Step 1: Clone the repository.

git clone https://github.com/ayush893singh/python-quiz-exam-system.git

Step 2: Open the project folder.

cd python-quiz-exam-system

Step 3: Run the Python file.

python QuizExamSystem.py

Application Menu

=============================================
           PYTHON QUIZ EXAM SYSTEM
=============================================

1. Start New Exam
2. View Exam History
3. View Leaderboard
4. Exit

Choose option:

Exam Result

# After completing the examination, the application displays:

- Student Name
- Total Marks
- Obtained Marks
- Percentage
- Pass/Fail Status

# Database

The application uses SQLite3 to store examination results permanently.

The database file "quiz_results.db" is automatically created when the application runs for the first time.

# Learning Objectives

This project helps beginners understand:

- Python functions and modules
- Conditional statements and loops
- Lists and dictionaries
- Random question selection
- Time-based programming
- SQLite database operations
- CRUD and result management

# Future Improvements

- Add more quiz categories.
- Add difficulty levels.
- Add negative marking.
- Add a graphical user interface.
- Add student login and registration.
- Add a continuously updating exam timer.

# Author

Ayush Singh

GitHub: "ayush893singh" (https://github.com/ayush893singh)

# Licens

This project is open-source and available for educational purposes.

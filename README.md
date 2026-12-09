# AccuKnox AI Security Engineer Trainee Assessment

## Assignment 1: Python and Database Tasks

### Question 1: API Data Retrieval and Storage
- Fetches book data from the Open Library REST API.
- Extracts title, author, and publication year.
- Stores book records in SQLite.
- Retrieves and displays stored records.
- Handles API request errors.

### Question 2: Data Processing and Visualization
- Fetches student grade records from an API.
- Calculates the overall average score.
- Calculates average scores for individual students.
- Creates a bar chart using Matplotlib.
- Saves the chart as an image.
- Assumption: The API provides student grade records with a numeric grade_point field.

### Question 3: CSV Data Import to Database
- Reads user information from a CSV file.
- Extracts name and email fields.
- Creates a users table in SQLite.
- Inserts user records into the database.
- Retrieves and displays stored users.
- Avoids duplicate email entries.

## Technologies Used
- Python
- Requests
- SQLite
- Matplotlib
- CSV
- JSON

## Project Structure

text
assignment-1/
├── question-1/
│   └── books_api.py
├── question-2/
│   └── student_scores.py
└── question-3/
    ├── import_users.py
    └── users.csv


## Installation

Install required libraries:

pip install requests matplotlib

## How to Run

### Question 1
python assignment-1/question-1/books_api.py

### Question 2
python assignment-1/question-2/student_scores.py

### Question 3
python assignment-1/question-3/import_users.py

## Databases
- books.db
- users.db

These databases are created locally when the Python scripts run.

## Question 4: Most Complex Python Code

[Books API Retrieval and SQLite Integration](assignment-1/question-1/books_api.py)

## Question 5: Most Complex Database Code

[CSV Data Import to SQLite Database](assignment-1/question-3/import_users.py)

## Author
Nidhi Nariya

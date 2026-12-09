import requests
import sqlite3

API_URL = "https://openlibrary.org/search.json?q=python&limit=10"


def fetch_books():
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()

        data = response.json()
        docs = data.get("docs", [])

        books = []

        for book in docs:
            books.append({
                "title": book.get("title", "Unknown"),
                "author": ", ".join(book.get("author_name", ["Unknown"])),
                "year": book.get("first_publish_year", 0)
            })

        return books

    except requests.RequestException as error:
        print("API Error:", error)
        return []


def save_and_display(books):
    conn = sqlite3.connect("books.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            author TEXT,
            year INTEGER
        )
    """)

    for book in books:
        cursor.execute("""
            INSERT INTO books (title, author, year)
            VALUES (?, ?, ?)
        """, (book["title"], book["author"], book["year"]))

    conn.commit()

    cursor.execute("SELECT * FROM books")
    rows = cursor.fetchall()

    print("\nBooks Stored in Database:\n")

    for row in rows:
        print(row)

    conn.close()


if _name_ == "_main_":
    books = fetch_books()
    save_and_display(books)

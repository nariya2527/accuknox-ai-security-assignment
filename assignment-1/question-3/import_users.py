import csv
import sqlite3
from pathlib import Path

# File paths
BASE_DIR = Path(_file_).parent
CSV_FILE = BASE_DIR / "users.csv"
DB_FILE = BASE_DIR / "users.db"


def import_users():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    try:
        # Create users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL
            )
        """)

        # Read data from CSV file
        with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            if not {"name", "email"}.issubset(reader.fieldnames or []):
                raise ValueError("CSV must contain name and email columns.")

            for row in reader:
                cursor.execute("""
                    INSERT OR IGNORE INTO users (name, email)
                    VALUES (?, ?)
                """, (row["name"], row["email"]))

        conn.commit()
        print("User data imported successfully!")

        # Display stored users
        cursor.execute("SELECT * FROM users")
        for user in cursor.fetchall():
            print(user)

    except (OSError, sqlite3.Error, ValueError) as error:
        conn.rollback()
        print("Error:", error)

    finally:
        conn.close()


if _name_ == "_main_":
    import_users()

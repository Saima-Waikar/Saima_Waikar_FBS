
import sqlite3
from pathlib import Path

# Database file location
DB_PATH = Path(__file__).resolve().parent.parent / "food_waste.db"


# Connect to database
def get_connection():
    return sqlite3.connect(DB_PATH)


# Create table
def create_table():

    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS food_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL COLLATE NOCASE UNIQUE,
                quantity INTEGER NOT NULL CHECK(quantity > 0),
                donated INTEGER DEFAULT 0
            )
        """)

        connection.commit()
        return True

    except sqlite3.Error as e:
        print("Database Error:", e)
        return False

    finally:
        if connection:
            connection.close()

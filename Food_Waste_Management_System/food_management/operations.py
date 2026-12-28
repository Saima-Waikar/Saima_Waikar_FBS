
import sqlite3
from .database import get_connection


# 1. Add Food
def add_food(name, quantity):

    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "INSERT INTO food_items (name, quantity) VALUES (?, ?)",
            (name, quantity)
        )

        connection.commit()
        print("Food added successfully!")

    except sqlite3.IntegrityError:
        print("This food item already exists!")

    except sqlite3.Error as e:
        print("Database Error:", e)

    finally:
        if connection:
            connection.close()


# 2. View Food
def view_food():

    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM food_items")
        foods = cursor.fetchall()

        if not foods:
            print("No food available.")
            return

        print("\n--- FOOD DETAILS ---")

        for food in foods:
            available = food[2] - food[3]

            print("\nFood ID:", food[0])
            print("Food Name:", food[1])
            print("Total Quantity:", food[2])
            print("Donated:", food[3])
            print("Available:", available)

    except sqlite3.Error as e:
        print("Database Error:", e)

    finally:
        if connection:
            connection.close()


# 3. Search Food
def search_food(name):

    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM food_items WHERE name = ?",
            (name,)
        )

        food = cursor.fetchone()

        if food:
            print("\nFood Found:", food[1])
            print("Total Quantity:", food[2])
            print("Donated:", food[3])
            print("Available:", food[2] - food[3])

        else:
            print("Food not found.")

    except sqlite3.Error as e:
        print("Database Error:", e)

    finally:
        if connection:
            connection.close()


# 4. Donate Food
def donate_food(name, amount):

    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM food_items WHERE name = ?",
            (name,)
        )

        food = cursor.fetchone()

        if not food:
            print("Food not found.")
            return

        available = food[2] - food[3]

        if amount > available:
            print("Invalid quantity! Not enough food available.")
            return

        cursor.execute(
            "UPDATE food_items SET donated = donated + ? WHERE id = ?",
            (amount, food[0])
        )

        connection.commit()

        print("Food donated successfully!")

    except sqlite3.Error as e:
        print("Database Error:", e)

    finally:
        if connection:
            connection.close()


# 5. Food Summary
def food_summary():

    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                COALESCE(SUM(quantity), 0),
                COALESCE(SUM(donated), 0)
            FROM food_items
        """)

        result = cursor.fetchone()

        total = result[0]
        donated = result[1]

        print("\n--- FOOD SUMMARY ---")
        print("Total Food:", total)
        print("Donated Food:", donated)
        print("Available Food:", total - donated)

    except sqlite3.Error as e:
        print("Database Error:", e)

    finally:
        if connection:
            connection.close()

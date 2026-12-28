from food_management.database import create_table

from food_management.operations import (
    add_food,
    view_food,
    search_food,
    donate_food,
    food_summary
)


# Get valid food name
def get_name(message):

    while True:

        try:
            name = input(message).strip()

            if name == "":
                print("Food name cannot be empty.")

            elif not any(char.isalpha() for char in name):
                print("Food name must contain letters.")

            elif not all(char.isalpha() or char.isspace() for char in name):
                print("Only letters and spaces are allowed.")

            else:
                return name

        except (EOFError, KeyboardInterrupt):
            print("\nInput cancelled.")
            return None


# Get valid positive integer
def get_number(message):

    while True:

        try:
            value = input(message).strip()

            if value == "":
                print("Input cannot be empty.")

            elif not value.isdigit():
                print("Please enter integer numbers only.")

            elif int(value) <= 0:
                print("Enter a positive number.")

            else:
                return int(value)

        except (EOFError, KeyboardInterrupt):
            print("\nInput cancelled.")
            return None


# Main program
def main():

    if not create_table():
        print("Unable to start the project.")
        return

    while True:

        try:

            print("\n--- FOOD WASTE MANAGEMENT SYSTEM ---")
            print("1. Add Food")
            print("2. View Food")
            print("3. Search Food")
            print("4. Donate Food")
            print("5. Food Summary")
            print("6. Exit")

            choice = input("Enter your choice: ").strip()

            if choice == "1":

                name = get_name("Enter food name: ")

                if name is None:
                    break

                quantity = get_number("Enter quantity: ")

                if quantity is None:
                    break

                add_food(name, quantity)

            elif choice == "2":

                view_food()

            elif choice == "3":

                name = get_name("Enter food name to search: ")

                if name is None:
                    break

                search_food(name)

            elif choice == "4":

                name = get_name("Enter food name to donate: ")

                if name is None:
                    break

                amount = get_number("Enter donation quantity: ")

                if amount is None:
                    break

                donate_food(name, amount)

            elif choice == "5":

                food_summary()

            elif choice == "6":

                print("Thank you for using the system!")
                break

            else:

                print("Invalid choice! Enter a number from 1 to 6.")

        except (EOFError, KeyboardInterrupt):
            print("\nProgram stopped safely.")
            break

        except Exception as e:
            print("Unexpected Error:", e)


if __name__ == "__main__":

    try:
        main()

    except Exception as e:
        print("Program Error:", e)

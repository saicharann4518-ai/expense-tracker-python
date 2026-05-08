import csv
from datetime import datetime

FILE_NAME = "expenses.csv"


def initialize_file():
    try:
        with open(FILE_NAME, 'x', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])
    except FileExistsError:
        pass


def add_expense():
    category = input("Enter category: ")
    amount = input("Enter amount: ")
    description = input("Enter description: ")

    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(FILE_NAME, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("Expense added successfully!\n")


def view_expenses():
    with open(FILE_NAME, 'r') as file:
        reader = csv.reader(file)

        for row in reader:
            print(row)


def calculate_total():
    total = 0

    with open(FILE_NAME, 'r') as file:
        reader = csv.reader(file)

        next(reader)

        for row in reader:
            total += float(row[2])

    print(f"\nTotal Expenses: ₹{total}\n")


def menu():
    initialize_file()

    while True:
        print("===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Calculate Total")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_expense()

        elif choice == '2':
            view_expenses()

        elif choice == '3':
            calculate_total()

        elif choice == '4':
            print("Exiting...")
            break

        else:
            print("Invalid choice")


menu()
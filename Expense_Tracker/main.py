
import csv
import os

expenses = []


# 1. Add Expense
def add_expense():
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")

    expense = {
        "name": name,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    print("Expense added successfully!")


# 2. View Expenses
def view_expenses():
    if not expenses:
        print("No expenses found!")
    else:
        for expense in expenses:
            print("Name:", expense["name"])
            print("Amount:", expense["amount"])
            print("Category:", expense["category"])
            print("-------------------")


# 3. Calculate Total Expenses
def total_expenses():
    total = 0

    for expense in expenses:
        total += expense["amount"]

    print("Total Expenses:", total)


# 4. Find Highest Expense
def highest_expense():
    if not expenses:
        print("No expenses found!")
        return

    highest = max(expenses, key=lambda expense: expense["amount"])

    print("Highest Expense:", highest["name"])
    print("Amount:", highest["amount"])
    print("Category:", highest["category"])


# 5. Save Expenses to CSV
def save_expenses():
    folder_path = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(folder_path, "expenses.csv")

    with open(csv_path, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["name", "amount", "category"]
        )

        writer.writeheader()
        writer.writerows(expenses)

    print("Expenses saved successfully!")
    print("File location:", csv_path)


# Main Program
add_expense()
add_expense()

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Highest Expense")
    print("5. Save Expenses")
    print("6. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "4":
        highest_expense()

    elif choice == "5":
        save_expenses()

    elif choice == "6":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")

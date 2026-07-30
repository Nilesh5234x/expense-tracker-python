import json
import os

FILE_NAME = "expenses.json"


def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            try:
                return json.load(file)
            except:
                return []
    return []


def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


def add_expense():
    expenses = load_expenses()

    title = input("Enter Expense Name: ")
    amount = float(input("Enter Amount: "))

    expense = {
        "title": title,
        "amount": amount
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("Expense Added Successfully!")


def view_expenses():
    expenses = load_expenses()

    if not expenses:
        print("No Expenses Found!")
        return

    total = 0

    for expense in expenses:
        print(f"{expense['title']} - ₹{expense['amount']}")
        total += expense["amount"]

    print(f"\nTotal Expense: ₹{total}")


while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")

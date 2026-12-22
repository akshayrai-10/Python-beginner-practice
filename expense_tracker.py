
import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"

def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

def add_expense(expenses):
    try:
        amount = float(input("Enter amount (₹): "))
        if amount <= 0:
            print("Amount must be positive!")
            return

        category = input("Enter category: ").strip().title()
        note = input("Enter description: ").strip()

        expense = {
            "amount": amount,
            "category": category,
            "note": note,
            "date": datetime.now().strftime("%d-%m-%Y")
        }

        expenses.append(expense)
        save_expenses(expenses)
        print("Expense added successfully!")

    except ValueError:
        print("Please enter a valid amount.")

def show_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    print("\n------ EXPENSE HISTORY ------")
    for item in expenses:
        print(
            f"{item['date']} | {item['category']} | "
            f"₹{item['amount']:.2f} | {item['note']}"
        )

def show_summary(expenses):
    if not expenses:
        print("No data available.")
        return

    total = sum(item["amount"] for item in expenses)
    highest = max(expenses, key=lambda x: x["amount"])

    print("\n------ EXPENSE SUMMARY ------")
    print(f"Total Expenses: ₹{total:.2f}")
    print(f"Number of Transactions: {len(expenses)}")
    print(f"Highest Expense: ₹{highest['amount']:.2f}")

    print("\nCategory-wise Spending:")
    categories = {}

    for item in expenses:
        category = item["category"]
        categories[category] = categories.get(category, 0) + item["amount"]

    for category, amount in categories.items():
        print(f"{category}: ₹{amount:.2f}")

def main():
    expenses = load_expenses()

    while True:
        print("\n===== SMART EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Summary")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice == "4":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()

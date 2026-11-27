import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"


def add_expense():
    amount = float(input("Enter amount (₹): "))
    category = input("Enter category: ").strip()
    description = input("Enter description: ").strip()
    date = datetime.now().strftime("%Y-%m-%d")

    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Date", "Amount", "Category", "Description"])

        writer.writerow([date, amount, category, description])

    print("Expense added successfully!")


def view_expenses():
    if not os.path.exists(FILE_NAME):
        print("No expenses recorded yet.")
        return

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    if len(rows) <= 1:
        print("No expenses recorded yet.")
        return

    print("\n--- Your Expenses ---")
    for row in rows:
        print(" | ".join(row))


def show_total():
    if not os.path.exists(FILE_NAME):
        print("No expenses recorded yet.")
        return

    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            total += float(row["Amount"])

    print(f"\nTotal spending: ₹{total:.2f}")


def main():
    while True:
        print("\n===== STUDENT EXPENSE TRACKER =====")
        print("1. Add expense")
        print("2. View expenses")
        print("3. View total spending")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_total()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()

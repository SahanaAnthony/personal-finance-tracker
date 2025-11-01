import csv
from datetime import datetime
import os

# File name for saving expenses
FILE_NAME = "expenses.csv"

# Ensure file exists with headers
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount", "Description"])

# Function to add an expense
def add_expense():
    date = datetime.now().strftime("%Y-%m-%d")
    category = input("Enter category (Food, Travel, Bills, etc.): ")
    amount = float(input("Enter amount spent: "))
    description = input("Enter description: ")

    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print(f"✅ Expense added successfully!")

# Function to display all expenses
def view_expenses():
    if not os.path.exists(FILE_NAME):
        print("⚠️ No expense data found.")
        return

    print("\n📘 All Expenses:")
    with open(FILE_NAME, mode="r") as file:
        reader = csv.reader(file)
        next(reader)  # Skip header
        for row in reader:
            print(f"Date: {row[0]} | Category: {row[1]} | Amount: ₹{row[2]} | Description: {row[3]}")
    print("-" * 50)

# Function to generate monthly report
def monthly_report():
    month = input("Enter month (e.g., 2025-11 for November 2025): ")
    total = 0
    category_totals = {}

    with open(FILE_NAME, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["Date"].startswith(month):
                amount = float(row["Amount"])
                total += amount
                category_totals[row["Category"]] = category_totals.get(row["Category"], 0) + amount

    if total == 0:
        print(f"❌ No expenses found for {month}.")
        return

    print(f"\n📅 Expense Report for {month}:")
    print("-" * 50)
    for category, amount in category_totals.items():
        print(f"{category}: ₹{amount:.2f}")
    print("-" * 50)
    print(f"💰 Total Expenses: ₹{total:.2f}")

# Function to search expenses by category
def search_by_category():
    category = input("Enter category to search: ").strip().lower()
    found = False

    with open(FILE_NAME, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["Category"].lower() == category:
                if not found:
                    print(f"\n🔍 Expenses in category '{category.capitalize()}':")
                    found = True
                print(f"{row['Date']} | ₹{row['Amount']} | {row['Description']}")

    if not found:
        print(f"❌ No expenses found under '{category}'.")

# Main program loop
def main():
    while True:
        print("\n===== Personal Finance Tracker =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Monthly Report")
        print("4. Search by Category")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            monthly_report()
        elif choice == "4":
            search_by_category()
        elif choice == "5":
            print("👋 Exiting Personal Finance Tracker. Goodbye!")
            break
        else:
            print("⚠️ Invalid choice. Please try again.")

# Run program
if __name__ == "__main__":
    main()

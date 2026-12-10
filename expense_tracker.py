"""
Student Expense Tracker: A Python-Based Expense Management System
Course: Computational Thinking and Programming (2026CSAE100)

Run: python expense_tracker.py
Data is stored in expenses.csv in the same folder as this script.
Only Python's standard library is required.
"""
import csv
import os
from datetime import datetime
from collections import defaultdict

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.csv")
FIELDS = ["expense_id", "date", "amount", "category", "description"]

def load_expenses():
    """Load expense records from CSV; return an empty list if no file exists."""
    records = []
    if not os.path.exists(DATA_FILE):
        return records
    try:
        with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                try:
                    row["amount"] = float(row["amount"])
                    records.append(row)
                except (ValueError, KeyError):
                    continue
    except (OSError, csv.Error) as error:
        print(f"Could not read data file: {error}")
    return records

def save_expenses(records):
    """Write all records safely to the CSV file."""
    try:
        with open(DATA_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            for record in records:
                writer.writerow({key: record.get(key, "") for key in FIELDS})
        return True
    except OSError as error:
        print(f"Could not save data: {error}")
        return False

def next_id(records):
    """Generate the next numeric ID."""
    ids = []
    for record in records:
        try:
            ids.append(int(record["expense_id"]))
        except (ValueError, KeyError):
            pass
    return str(max(ids, default=0) + 1)

def read_date(prompt="Enter date (YYYY-MM-DD) or press Enter for today: "):
    while True:
        value = input(prompt).strip()
        if not value:
            return date.today().isoformat()
        try:
            return datetime.strptime(value, "%Y-%m-%d").date().isoformat()
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD (example: 2026-11-26).")

def read_amount():
    while True:
        value = input("Enter amount (INR): ").strip()
        try:
            amount = float(value)
            if amount <= 0:
                print("Amount must be greater than zero.")
                continue
            return round(amount, 2)
        except ValueError:
            print("Please enter a valid numeric amount.")

def add_expense(records):
    print("\n--- Add Expense ---")
    expense_date = read_date()
    amount = read_amount()
    category = input("Category (Food/Travel/Books/Stationery/Other): ").strip()
    while not category:
        print("Category cannot be empty.")
        category = input("Category: ").strip()
    description = input("Description: ").strip()
    while not description:
        print("Description cannot be empty.")
        description = input("Description: ").strip()
    record = {
        "expense_id": next_id(records),
        "date": expense_date,
        "amount": amount,
        "category": category.title(),
        "description": description
    }
    records.append(record)
    if save_expenses(records):
        print("Expense added successfully.")
    return records

def view_expenses(records):
    print("\n--- All Expenses ---")
    if not records:
        print("No expense records found.")
        return
    print(f"{'ID':<5}{'Date':<13}{'Amount (INR)':>14}  {'Category':<16}Description")
    print("-" * 75)
    for r in sorted(records, key=lambda x: (x["date"], int(x["expense_id"]))):
        print(f"{r['expense_id']:<5}{r['date']:<13}{r['amount']:>14.2f}  {r['category']:<16}{r['description']}")
    print("-" * 75)
    print(f"Total records: {len(records)}")

def search_expenses(records):
    term = input("\nEnter a category or description keyword: ").strip().lower()
    if not term:
        print("Search term cannot be empty.")
        return
    matches = [r for r in records if term in r["category"].lower() or term in r["description"].lower()]
    if matches:
        view_expenses(matches)
    else:
        print("No matching expenses found.")

def show_summary(records):
    print("\n--- Expense Summary ---")
    if not records:
        print("No expense records available for summary.")
        return
    total = sum(r["amount"] for r in records)
    category_totals = defaultdict(float)
    month_totals = defaultdict(float)
    for r in records:
        category_totals[r["category"]] += r["amount"]
        month_totals[r["date"][:7]] += r["amount"]
    print(f"Total expenditure: INR {total:.2f}")
    print("\nCategory-wise expenditure:")
    for category, amount in sorted(category_totals.items(), key=lambda item: item[1], reverse=True):
        print(f"  {category:<18} INR {amount:.2f}")
    print("\nMonth-wise expenditure:")
    for month, amount in sorted(month_totals.items()):
        print(f"  {month}: INR {amount:.2f}")

def delete_expense(records):
    view_expenses(records)
    if not records:
        return records
    target = input("Enter expense ID to delete (or press Enter to cancel): ").strip()
    if not target:
        print("Deletion cancelled.")
        return records
    updated = [r for r in records if r["expense_id"] != target]
    if len(updated) == len(records):
        print("Expense ID not found.")
    elif save_expenses(updated):
        print("Expense deleted successfully.")
        return updated
    return records

def export_report(records):
    filename = "expense_report.txt"
    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write("STUDENT EXPENSE TRACKER - EXPENSE REPORT\n")
            file.write("=" * 45 + "\n")
            file.write(f"Generated on: {date.today().isoformat()}\n")
            file.write(f"Number of records: {len(records)}\n")
            file.write(f"Total expenditure: INR {sum(r['amount'] for r in records):.2f}\n\n")
            file.write("ID | Date | Amount (INR) | Category | Description\n")
            for r in records:
                file.write(f"{r['expense_id']} | {r['date']} | {r['amount']:.2f} | {r['category']} | {r['description']}\n")
        print(f"Report exported to {os.path.abspath(filename)}")
    except OSError as error:
        print(f"Could not export report: {error}")

def display_menu():
    print("\n" + "=" * 48)
    print("       STUDENT EXPENSE TRACKER")
    print("=" * 48)
    print("1. Add expense")
    print("2. View all expenses")
    print("3. Search expenses")
    print("4. View expense summary")
    print("5. Delete an expense")
    print("6. Export text report")
    print("0. Exit")
    print("=" * 48)

def main():
    records = load_expenses()
    print("Welcome! Your saved expense records have been loaded.")
    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            records = add_expense(records)
        elif choice == "2":
            view_expenses(records)
        elif choice == "3":
            search_expenses(records)
        elif choice == "4":
            show_summary(records)
        elif choice == "5":
            records = delete_expense(records)
        elif choice == "6":
            export_report(records)
        elif choice == "0":
            print("Thank you for using Student Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a number from 0 to 6.")

if __name__ == "__main__":
    main()

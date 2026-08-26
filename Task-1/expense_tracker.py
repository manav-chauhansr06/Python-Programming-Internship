# Personal Expense Tracker - Command-Line Application
# Python Programming Internship - Task 1

from datetime import datetime

expenses = []

CATEGORIES = {"food", "travel", "shopping", "bills", "other"}


def read_amount():
    while True:
        try:
            amount = float(input("Enter amount: ").strip())
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
            return amount
        except ValueError:
            print("Please enter a valid number.")


def read_category():
    while True:
        category = input(
            "Enter category (Food/Travel/Shopping/Bills/Other): "
        ).strip().lower()
        if category in CATEGORIES:
            return category.title()
        print("Invalid category. Please choose a listed category.")


def add_expense():
    amount = read_amount()
    category = read_category()
    note = input("Enter note (optional): ").strip()

    expenses.append({
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "category": category,
        "amount": amount,
        "note": note,
    })
    print("Expense added successfully.")


def view_expenses():
    if not expenses:
        print("No expenses recorded.")
        return

    print("\nExpenses")
    print("-" * 65)
    for index, expense in enumerate(expenses, start=1):
        note = f" | {expense['note']}" if expense["note"] else ""
        print(
            f"{index}. {expense['date']} | {expense['category']:<10} "
            f"| ₹{expense['amount']:.2f}{note}"
        )
    print("-" * 65)
    print(f"Total = ₹{calculate_total():.2f}")


def calculate_total():
    return sum(expense["amount"] for expense in expenses)


def show_summary():
    if not expenses:
        print("No expenses recorded.")
        return

    summary = {}
    for expense in expenses:
        category = expense["category"]
        summary[category] = summary.get(category, 0) + expense["amount"]

    print("\nExpense Summary")
    print("-" * 35)
    for category, total in sorted(summary.items()):
        print(f"{category:<12}: ₹{total:.2f}")
    print(f"{'Total':<12}: ₹{calculate_total():.2f}")


def save_records():
    if not expenses:
        print("No expenses to save.")
        return

    filename = "expense_records.txt"
    with open(filename, "w", encoding="utf-8") as file:
        file.write("Personal Expense Tracker Records\n")
        file.write("=" * 50 + "\n")
        for expense in expenses:
            file.write(
                f"{expense['date']} | {expense['category']} | "
                f"₹{expense['amount']:.2f} | {expense['note']}\n"
            )
        file.write(f"\nTotal: ₹{calculate_total():.2f}\n")

    print(f"Records saved to {filename}.")


def main():
    while True:
        print("\n=== Personal Expense Tracker ===")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Summary")
        print("4. Save Records")
        print("5. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            save_records()
        elif choice == "5":
            print("Thank you for using Personal Expense Tracker.")
            break
        else:
            print("Invalid choice. Please select 1-5.")


if __name__ == "__main__":
    main()

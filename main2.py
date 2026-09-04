import csv

expenses = []


def load_expenses():
    try:
        with open("expenses.csv", "r") as file:
            reader = csv.reader(file)

            for row in reader:
                if len(row) == 3:
                    expense = {
                        "name": row[0],
                        "category": row[1],
                        "amount": float(row[2])
                    }

                    expenses.append(expense)

    except FileNotFoundError:
        pass


def save_all_expenses():
    with open("expenses.csv", "w", newline="") as file:
        writer = csv.writer(file)

        for expense in expenses:
            writer.writerow([
                expense["name"],
                expense["category"],
                expense["amount"]
            ])


def show_menu():
    print("\n" + "=" * 40)
    print("     PERSONAL EXPENSE TRACKER")
    print("=" * 40)
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Search Expense")
    print("5. Delete Expense")
    print("6. Category-wise Summary")
    print("7. Highest Expense")
    print("8. Lowest Expense")
    print("9. Expense Count")
    print("10. Exit")


def add_expense():
    print("\n--- Add Expense ---")

    name = input("Enter expense name: ")
    category = input("Enter category: ")

    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount! Please enter a number.")
        return

    expense = {
        "name": name,
        "category": category,
        "amount": amount
    }

    expenses.append(expense)
    save_all_expenses()

    print("Expense added successfully and saved to CSV!")


def view_expenses():
    print("\n--- All Expenses ---")

    if not expenses:
        print("No expenses found.")
        return

    for i, expense in enumerate(expenses, start=1):
        print(
            f"{i}. Name: {expense['name']} | "
            f"Category: {expense['category']} | "
            f"Amount: ₹{expense['amount']}"
        )


def total_expense():
    total = sum(expense["amount"] for expense in expenses)

    print("\n--- Total Expense ---")
    print(f"Total Expense: ₹{total}")


def search_expense():
    print("\n--- Search Expense ---")

    keyword = input("Enter expense name or category: ").lower()
    found = False

    for expense in expenses:
        if (
            keyword in expense["name"].lower()
            or keyword in expense["category"].lower()
        ):
            print(
                f"Name: {expense['name']} | "
                f"Category: {expense['category']} | "
                f"Amount: ₹{expense['amount']}"
            )
            found = True

    if not found:
        print("No matching expense found.")


def delete_expense():
    print("\n--- Delete Expense ---")

    if not expenses:
        print("No expenses available to delete.")
        return

    view_expenses()

    try:
        number = int(input("\nEnter expense number to delete: "))

        if 1 <= number <= len(expenses):
            deleted_expense = expenses.pop(number - 1)
            save_all_expenses()

            print(
                f"Expense '{deleted_expense['name']}' "
                "deleted successfully!"
            )
        else:
            print("Invalid expense number.")

    except ValueError:
        print("Please enter a valid number.")


def category_summary():
    print("\n--- CATEGORY-WISE EXPENSE SUMMARY ---")

    if not expenses:
        print("No expenses found.")
        return

    categories = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in categories:
            categories[category] += amount
        else:
            categories[category] = amount

    for category, total in categories.items():
        print(f"{category}: ₹{total}")


def highest_expense():
    print("\n--- HIGHEST EXPENSE ---")

    if not expenses:
        print("No expenses found.")
        return

    highest = max(expenses, key=lambda expense: expense["amount"])

    print(f"Name: {highest['name']}")
    print(f"Category: {highest['category']}")
    print(f"Amount: ₹{highest['amount']}")


def lowest_expense():
    print("\n--- LOWEST EXPENSE ---")

    if not expenses:
        print("No expenses found.")
        return

    lowest = min(expenses, key=lambda expense: expense["amount"])

    print(f"Name: {lowest['name']}")
    print(f"Category: {lowest['category']}")
    print(f"Amount: ₹{lowest['amount']}")


def expense_count():
    print("\n--- EXPENSE COUNT ---")
    print(f"Total number of expenses: {len(expenses)}")


load_expenses()


while True:
    show_menu()

    choice = input("\nEnter your choice (1-10): ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expense()

    elif choice == "4":
        search_expense()

    elif choice == "5":
        delete_expense()

    elif choice == "6":
        category_summary()

    elif choice == "7":
        highest_expense()

    elif choice == "8":
        lowest_expense()

    elif choice == "9":
        expense_count()

    elif choice == "10":
        print("\nThank you for using Personal Expense Tracker!")
        break

    else:
        print("\nInvalid choice! Please enter a number between 1 and 10.")
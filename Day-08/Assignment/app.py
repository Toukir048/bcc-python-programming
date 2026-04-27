import os

FILENAME = "expenses.txt"


def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    description = input("Enter expense description: ")
    amount = float(input("Enter amount: "))

    with open(FILENAME, "a") as file:
        file.write(f"{date},{description},{amount}\n")

    print("Expense added successfully!")


def display_expenses():
    if not os.path.exists(FILENAME):
        print("No expense file found.")
        return

    print("\n" + "=" * 60)
    print(f"{'ALL EXPENSES':^60}")
    print("=" * 60)
    print(f"{'Date':<15}{'Description':<30}{'Amount'}")
    print("-" * 60)

    with open(FILENAME, "r") as file:
        for line in file:
            date, description, amount = line.strip().split(",")
            print(f"{date:<15}{description:<30}{float(amount):,.2f}")

    print("=" * 60)


def calculate_total_spending():
    if not os.path.exists(FILENAME):
        print("No expense file found.")
        return

    total = 0

    with open(FILENAME, "r") as file:
        for line in file:
            date, description, amount = line.strip().split(",")
            total += float(amount)

    print(f"\nTotal Spending: {total:,.2f} BDT")


def search_expense():
    if not os.path.exists(FILENAME):
        print("No expense file found.")
        return

    keyword = input("Enter description keyword to search: ").lower()
    found = False

    print("\nSearch Results:")
    print("-" * 60)

    with open(FILENAME, "r") as file:
        for line in file:
            date, description, amount = line.strip().split(",")

            if keyword in description.lower():
                print(f"{date:<15}{description:<30}{float(amount):,.2f}")
                found = True

    if not found:
        print("No matching expense found.")


def verify_data_preserved():
    if not os.path.exists(FILENAME):
        print("No expense file found.")
        return

    print("\nData Preservation Check:")
    print("-" * 60)

    with open(FILENAME, "r") as file:
        lines = file.readlines()

    print(f"Total saved expenses: {len(lines)}")
    print("All previous data is preserved because append mode was used.")


while True:
    print("\n===== DAILY EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. Display All Expenses")
    print("3. Calculate Total Spending")
    print("4. Search Expense")
    print("5. Verify Data Preserved")
    print("6. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        display_expenses()
    elif choice == "3":
        calculate_total_spending()
    elif choice == "4":
        search_expense()
    elif choice == "5":
        verify_data_preserved()
    elif choice == "6":
        print("Program exited.")
        break
    else:
        print("Invalid choice! Please try again.")
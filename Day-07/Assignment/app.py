transactions = []


def add_income(description, amount, category="Salary"):
    transactions.append({
        "type": "income",
        "description": description,
        "amount": amount,
        "category": category
    })


def add_expense(description, amount, category="General"):
    transactions.append({
        "type": "expense",
        "description": description,
        "amount": amount,
        "category": category
    })


def show_summary():
    print("=" * 70)
    print(f"{'PERSONAL FINANCE SUMMARY':^70}")
    print("=" * 70)
    print(f"{'Type':<12}{'Description':<25}{'Category':<18}{'Amount'}")
    print("-" * 70)

    for transaction in transactions:
        print(
            f"{transaction['type'].title():<12}"
            f"{transaction['description']:<25}"
            f"{transaction['category']:<18}"
            f"{transaction['amount']:,.2f}"
        )

    total_income = sum(t["amount"] for t in transactions if t["type"] == "income")
    total_expense = sum(t["amount"] for t in transactions if t["type"] == "expense")
    balance = total_income - total_expense

    print("-" * 70)
    print(f"{'Total Income:':<55}{total_income:,.2f}")
    print(f"{'Total Expense:':<55}{total_expense:,.2f}")
    print(f"{'Current Balance:':<55}{balance:,.2f}")
    print("=" * 70)


def find_largest(transaction_type):
    filtered_transactions = [
        transaction for transaction in transactions
        if transaction["type"] == transaction_type
    ]

    if not filtered_transactions:
        print(f"No {transaction_type} transactions found.")
        return

    largest = max(filtered_transactions, key=lambda transaction: transaction["amount"])

    print(f"\nLargest {transaction_type.title()}:")
    print(f"Description: {largest['description']}")
    print(f"Category: {largest['category']}")
    print(f"Amount: {largest['amount']:,.2f}")


add_income("Monthly Salary", 45000, "Salary")
add_income("Freelance Project", 12000, "Freelance")
add_income("Bonus", 8000, "Salary")
add_income("Gift Money", 3000, "Gift")
add_income("Online Work", 6500, "Freelance")

add_expense("House Rent", 15000, "Housing")
add_expense("Groceries", 6500, "Food")
add_expense("Internet Bill", 1200, "Utilities")
add_expense("Transport", 3000, "Travel")
add_expense("Shopping", 5000, "Personal")

show_summary()
find_largest("income")
find_largest("expense")
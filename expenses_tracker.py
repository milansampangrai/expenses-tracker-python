# Expenses Tracker
expensesList = []  # List of dictionaries
print("Welcome to expenses tracker.")

while True:
    print("\n=== MENU ===")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Expenses Amount")
    print("4. Exit")

    choice = int(input("Enter the choice number (1-4): "))

    # ADD EXPENSE
    if choice == 1:
        date = input("Enter the date: ")
        category = input("Enter the category (food, shopping, etc.): ")
        description = input("Enter the description: ")
        amount = float(input("Enter the expense amount: "))

        expense = {
            "date": date,
            "Category": category,
            "description": description,
            "amount": amount
        }

        expensesList.append(expense)
        print("Expense added successfully!")

    # VIEW ALL EXPENSES
    elif choice == 2:
        if len(expensesList) == 0:
            print("No expenses added.")
        else:
            print("\nShowing All Expenses:\n")
            count = 1
            for each_expense in expensesList:
                print(f"Expense #{count}")
                print(f" Date: {each_expense['date']}")
                print(f" Category: {each_expense['Category']}")
                print(f" Description: {each_expense['description']}")
                print(f" Amount: {each_expense['amount']}\n")
                count += 1

    # VIEW TOTAL EXPENSES
    elif choice == 3:
        total = 0
        for e in expensesList:
            total += e["amount"]
        print(f"\nTotal Expenses Amount = {total}")

    # EXIT
    elif choice == 4:
        print("Thanks For Using Our Program")
        break

    else:
        print("Invalid choice. Please enter 1-4.")

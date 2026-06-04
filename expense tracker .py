# Expense Tracker

expenses = []

while True:
    print("\n----- Expense Tracker -----")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total Spending")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = float(input("Enter expense amount: ₹"))
        expenses.append(amount)
        print("Expense added successfully!")

    elif choice == "2":
        print("\nExpenses:")
        for expense in expenses:
            print("₹", expense)

    elif choice == "3":
        total = sum(expenses)
        print("Total Spending: ₹", total)

    elif choice == "4":
        print("Exiting Expense Tracker...")
        break

    else:
        print("Invalid choice! Try again.")
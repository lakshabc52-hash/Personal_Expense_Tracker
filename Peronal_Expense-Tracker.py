# Personal Expense Tracker
income = 0
expense = 0
while True:

    print("\n===== Personal Expense Tracker =====")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Summary")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # Add Income
    if choice == "1":
        amount = float(input("Enter income amount: "))
        income += amount
        print("Income added successfully!")

    # Add Expense
    elif choice == "2":
        amount = float(input("Enter expense amount: "))
        expense += amount
        print("Expense added successfully!")

    # View Summary
    elif choice == "3":

        balance = income - expense

        print("\n------ Financial Summary ------")
        print("Total Income :", income)
        print("Total Expense:", expense)
        print("Remaining Balance:", balance)

    # Exit Program
    elif choice == "4":
        print("Program Closed")
        break

    else:
        print("Invalid Choice!")
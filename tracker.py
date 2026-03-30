from datetime import datetime
def add_expense():
    try:
        n = int(input("How many expenses you want to add? "))
    except ValueError:
        print("Invalid number!")
        return

    with open("expenses.txt", "a") as f:
        for i in range(n):
            print(f"\nExpense {i+1}:")

            amount = input("Enter amount: ")
            if not amount.replace('.', '', 1).isdigit():
                print("Invalid amount! Skipping...")
                continue

            category = input("Enter category (food, travel, shopping, etc): ")
            date = datetime.now().strftime("%Y-%m-%d")

            f.write(f"{amount},{category},{date}\n")

    print(f"\n{n} expenses processed ✅")
def view_expenses():
    try:
        with open("expenses.txt", "r") as f:
            print("\n--- All Expenses ---")
            for line in f:
                parts = line.strip().split(",")

                if len(parts) == 3:
                    amount, category, date = parts
                elif len(parts) == 2:
                    amount, category = parts
                    date = "No Date"
                else:
                    continue

                print(f"₹{amount} | {category} | {date}")
    except FileNotFoundError:
        print("No expenses found.")



def total_expense():
    total = 0
    try:
        with open("expenses.txt", "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) >= 1:
                    amount = parts[0]
                    if amount.replace('.', '', 1).isdigit():
                        total += float(amount)

        print(f"\nTotal Expense: ₹{total}")
    except FileNotFoundError:
        print("No data found.")



def category_summary():
    summary = {}
    try:
        with open("expenses.txt", "r") as f:
            for line in f:
                parts = line.strip().split(",")

                if len(parts) >= 2:
                    amount = parts[0]
                    category = parts[1]

                    if amount.replace('.', '', 1).isdigit():
                        summary[category] = summary.get(category, 0) + float(amount)

        print("\n--- Category Summary ---")
        for cat, amt in summary.items():
            print(f"{cat}: ₹{amt}")
    except FileNotFoundError:
        print("No data found.")

while True:
    print("\n====== Expense Tracker ======")
    print("1. Add Expenses")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Category Summary")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expense()
    elif choice == "4":
        category_summary()
    elif choice == "5":
        print("Exiting... 👋")
        break
    else:
        print("Invalid choice! Try again.")

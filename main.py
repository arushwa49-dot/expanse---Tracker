

transactions =[{
    "amount":500, "type":"expense", "category": "Food", "date": "01/12/2026", "description": "Lunch"
}]

transactions.append({
    "amount": 200, 
    "type": "expense", 
    "category": "Travel",
    "date": "02/09/2026",
    "description": "Bus fare"
})

def add_transaction():
    amount = int(input("Enter the expense amount: "))
    category = input("Enter a category: ")
    transaction_type = input("Enter your transaction type: ")
    date = input("Enter transaction date (DD/MM/YYYY): ")
    description = input("Enter description: ")

    transactions.append({
    "amount": amount,
    "type": transaction_type,
    "category": category,
    "date": date,
    "description": description
})

def view_transactions():
    for transaction in transactions:
        print("---------------------------------")
        print(f"Amount:  ₹{transaction['amount']}")
        print(f"Category: {transaction['category']}")
        print(f"Date: {transaction['date']}")
        print(f"Description: {transaction['description']}")
        print("------------------------------------")

def calculate_total():
    total = 0 
    for transaction in transactions:
        total += transaction["amount"]

    print(f"Total expenses: ₹{total}")

def calculate_balance():
    total_income = 0 
    total_expenses = 0

    for transaction in transactions:
        if transaction["type"] == "expense":
            total_expenses += transaction["amount"]
        elif transaction["type"] == "income":
            total_income += transaction["amount"]

    balance = total_income - total_expenses
    print(f"Total Income: ₹{total_income}")
    print(f"Total Expenses: ₹{total_expenses}")
    print(f"Remaining Balance: ₹{balance}")
def delete_transaction():
    if not transactions:
        print("No transactions available.")
    for index, transaction in enumerate(transactions):
        print(index, transaction["category"])


    choice = int(input("Enter transaction number to delete: "))
    if 0 <= choice < len(transactions):
        transactions.pop(choice)
        print("Transaction deleted  successfully!")
    else: 
        print("Invalid transaction number")

def update_transaction():
    for index, transaction in enumerate(transactions):
        print(index, transaction["category"], transaction["amount"], transaction["type"],transaction["date"], transaction["description"])
    
    choice = int(input("Enter transaction number to update: "))

    if 0 <= choice < len(transactions):
        selected_transaction = transactions[choice]

        new_amount = float(input("Enter new  amount: "))
        selected_transaction["amount"] = new_amount

        new_category = input("Enter new category: ")
        selected_transaction["category"] = new_category
        while True:
            new_type = input("Enter new type (income/expense): ").lower()

            if new_type == "income" or new_type == "expense":
                break
            else:
                print("Invalid type. Try again.")
        selected_transaction["type"] = new_type

        new_date = input("Enter new date(dd/mm/yy): ")
        selected_transaction["date"] = new_date

        new_description = input("Enter new description: ")
        selected_transaction["description"] = new_description

        print("Transaction updated successfully!")

    else: 
        print("Invalid transaction number")

def main_menu():
    while True:
        choice = input("Enter your choice: ")
        if choice == "1":
            add_transaction()
        elif choice == "2":
            view_transactions()
        elif choice == "3":
            calculate_total()
        elif choice == "4":
            calculate_balance()
        elif choice == "5": 
            delete_transaction()
        elif choice == "6":
            update_transaction() 
        elif choice == "7": 
            print("Thank you for using Expense Tracker!")
            break
        else: 
            print("Invalid choice. Try again.")
        print("\n===== EXPENSE TRACKER =======")
        print("1. Add Transaction")
        print("2. View Transaction")
        print("3. Calculate Total Expenses")
        print("4. Calculate Balance")
        print("5. Delete Transaction")
        print("6. Update Transaction")
        print("7. Exit")



main_menu()


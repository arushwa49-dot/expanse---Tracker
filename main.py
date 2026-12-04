import json

from datetime import datetime


def load_transactions():
    try:
        with open("transactions.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return[]

transactions = load_transactions()

def add_transaction():
    while True: 
        try:
            amount = float(input("Enter the expense amount: "))
            if amount > 0:
                break
            else:
                print("Amount must be greater than zero.")
        except ValueError:
           print("Please enter a valid number.")
    while True:
        category = input("Enter a category: ").strip()
        if not category:
            print("Please enter a category.")
        else:
            break
    while True:
        transaction_type = input("Enter your transaction type: ").lower()
        if transaction_type == "income" or transaction_type == "expense":
            break
        else:
            print("Please enter a valid type (income/expense): ")
    while True:
        try:
            date = input("Enter transaction date (DD/MM/YYYY): ")
            datetime.strptime(date, "%d/%m/%Y")
            break
        except ValueError:
            print("Invalid date please DD/MM/YYY.")
    description = input("Enter description: ")
            
    transactions.append({
        "amount": amount,
        "type": transaction_type,
        "category": category,
        "date": date,
        "description": description

    
})

    print("Transaction added successfully!")
    save_transactions()


def view_transactions():
    if not transactions:
        print("No transactions available.")
        return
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
        return
    for index, transaction in enumerate(transactions):
        print(index, transaction["category"])


    choice = int(input("Enter transaction number to delete: "))
    if 0 <= choice < len(transactions):
        transactions.pop(choice)
        save_transactions()
        print("Transaction deleted  successfully!")
    else: 
        print("Invalid transaction number")

def update_transaction():
    if not transactions:
        print("No transactions available.")
        return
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
        save_transactions()
    else: 
        print("Invalid transaction number")


def save_transactions():
    with open("transactions.json" , "w") as file:
        json.dump(transactions , file, indent=4)
        
    print("Data saved successfully!")
    
def search_transactions():
    search_category = input("Enter category to search: ").strip()
    found = False
    for transaction in transactions:
        if transaction["category"].lower() == search_category.lower():
            print(transaction)
            found = True
    if not found:
        print("No transaction found.")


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
            search_transactions()
        elif choice == "8": 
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
        print("7. Search Transaction")
        print("8. Exit")



main_menu()


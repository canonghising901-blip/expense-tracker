expenses=[]

def add_expense():
    date=input("Enter date (YYYY-MM-DD):")
    category=input("Enter category: ")
    amount=float(input("Enter amount :"))

    expense={
        "date":date,
        "category":category,
        "amount":amount
    }

    expenses.append(expense)
    print("Expenses added successfully.")

def show_expenses():
    if not expenses:
        print("No expenses record!")
        return
    for e in expenses:
        print(e["date"],"-",e["category"],"-",e["amount"])

def total_spending():
    total=sum(e["amount"] for e in expenses)
    print("total spending:",total)

def highest_expense():
    high=max(expenses,key=lambda x : x["amount"])
    print(f"Highest expense:",high)

def save_to_file():
    with open("expenses.txt","w") as f:
        for e in expenses:
            line=f'{e["date"]},{e["category"]},{e["amount"]}\n'
            f.write(line)
              

    print("expense saved to file.")

while True:

    print("\nExpense Tracker")
    print("1 Add Expense")
    print("2 Show Expenses")
    print("3 Total Spending")
    print("4 Highest Expense")
    print("5 Save to File")
    print("6 Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        show_expenses()

    elif choice == "3":
        total_spending()

    elif choice == "4":
        highest_expense()

    elif choice == "5":
        save_to_file()

    elif choice == "6":
        break
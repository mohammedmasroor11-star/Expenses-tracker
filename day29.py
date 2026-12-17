dictionary = {
    1:{
        "Name":"Breakfast",
        "Category":"Food",
        "Amount": 50
    },

    2:{
        "Name":"Bus",
        "Category":"Travel",
        "Amount": 100
    },

    3:{
        "Name":"Shirt",
        "Category":"Shopping",
        "Amount": 500
    },

    4:{
        "Name":"Games",
        "Category":"gaming",
        "Amount": 1200
    }
}   

def add_expenses():
    add_new_expenses = input("Do you want to add a new Expenses? (yes/no): ")
    if add_new_expenses.lower() != "yes":
        return

    new_expenses_name = input("Enter the new Expenses name: ")
    for details in dictionary.values():
     if details["Name"] == new_expenses_name:
        print(f"Expenses {new_expenses_name} already exists.")
        return
    while True:
        try:
            add_Amount = int(input("Enter the new Expenses Amount: "))
            if add_Amount > 0:
                break
            print("Catogory must be greater than 0.")
        except ValueError:
            print("Invalid input! Please enter numbers only.")

    new_expenses_Category = input("Enter the name of the Category: ")
    
    new_id = len[dictionary] + 1 
    dictionary[new_id] = {
        "Name": new_expenses_name,
        "Category": new_expenses_Category,
        "Amount": add_Amount,
    }
    print(f"New Expenses {new_expenses_name} added successfully.")

def view_expenses():
    print("\nAll Expenses Details:")
    for expense_id, details in dictionary.items():
        print(f"\n{expense_id}" )
        print("Name:", details["Name"])
        print("Category:", details["Category"])
        print(f"Amount: {details['Amount']}")

def search_Category():
    Category = input("Enter your Category: ").strip().lower()
    found = False

    for expense_id, details in dictionary.items():
        if details["Category"].lower() == Category:
            print(f"\nExpense ID: {expense_id}")
            print("Name:", details["Name"])
            print("Category:", details["Category"])
            print("Amount:", details["Amount"])
            found = True

    if not found:
        print("No expenses found in that Category.")

def total_expenses():
    Total=0
    for details in dictionary.items():
      Total += details["Amount"] 
    print(f"your total Amount is: {Total}")

def Highest():
    highest = 0
    for details in dictionary.items():
     if details ["Amount"] > highest:
        highest = details["Amount"]
        name = details ["Name"]
    print(f"Higest expenses is:{name}-{highest}")
    return
while True:
    print("\n1. Add expense")
    print("2. View expenses")
    print("3. Search by Category")
    print("4. Total expenses")
    print("5. Highest expense")
    print("6. Exit")
    try:
     choice = int(input("Enter your choice 1-6:"))
    except ValueError:
     print("Enter number only")
     continue

    if choice == 1:
     add_expenses()
    elif choice == 2:
     view_expenses()
    elif choice == 3:
     search_Category()   
    elif choice == 4:
     total_expenses()
    elif choice == 5:
     Highest()
    elif choice == 6:
         print("Exiting..")
         break
    else:
        print("Invalid choice. Please enter a number from 1 to 6.")
   


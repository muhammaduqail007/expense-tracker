from analysis import total_expenses
from storage import delete_expense,add_expense,view_expenses,read_expense,edit_expense
expenses = []
read_expense(expenses)
while True:

    print("=========Expense Tracker=========")
    print("1.Add Expense")
    print("2.Delete an expense")
    print("3.View Expenses")
    print("4.Total spent amount")
    print("5.Edit an expense")
    print("6.Exit")

    choice = input("\nEnter your choice: ").strip()
    if choice == '1':
        add_expense(expenses)
    elif choice == '2':
        delete_expense(expenses)
    elif choice=='3':
        view_expenses(expenses)
    elif choice=='4':
        print(f"The total amount spent is: {total_expenses()}")
    elif choice=='5':
        edit_expense(expenses)
    elif choice == '6':
        print("Goodbye!!!!")
        break
    else:
        print("INVALID CHOICE!!!!")


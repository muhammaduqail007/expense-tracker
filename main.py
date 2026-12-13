from analysis import total_expenses,sort_expenses
from storage import delete_expense,add_expense,view_expenses,read_expense,edit_expense
expenses = []
read_expense(expenses)
while True:

    print("\n=========Expense Tracker=========")
    print("1.Add Expense")
    print("2.Delete an expense")
    print("3.View Expenses")
    print("4.Total spent amount")
    print("5.Edit an expense ")
    print("6.Sort by Amount ")
    print("7.Exit")

    choice = input("Enter your choice: ").strip()
    if choice == '1':
        add_expense(expenses)
    elif choice == '2':
        delete_expense(expenses)
    elif choice=='3':
        view_expenses(expenses)
    elif choice=='4':
        if not expenses:
            print("No expenses found!!")
        else:
            print(f"The total amount spent is: {total_expenses(expenses):.2f}")
    elif choice=='5':
        edit_expense(expenses)
    elif choice=='6':
        if not expenses:
            print("No expenses found!!")
        else:
            sorted_expenses=sort_expenses(expenses)
            view_expenses(sorted_expenses)


    elif choice == '7':
        print("Goodbye!!!!")
        break
    else:
        print("INVALID CHOICE!!!!")


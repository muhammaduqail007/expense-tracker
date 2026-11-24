from analysis import total_expenses,average_daily_expense
from storage import delete_expense,add_expense,view_expenses,read_expense,edit_expense
expenses = []
read_expense(expenses)
while True:

    print("========Expense Tracker========")
    print("1.Add Expense")
    print("2.Delete an expense")
    print("3.View Expenses")
    print("4.Total spent amount")
    print("5.Average daily expenses")
    print("6.Edit an expense")
    print("7.Exit")

    choice = input("\nEnter your choice: ").strip()
    if choice == '1':
        add_expense(expenses)
    elif choice == '2':
        delete_expense()
    elif choice=='3':
        view_expenses()
    elif choice=='4':
        print(f"The total amount spent is: {total_expenses()}")
    elif choice=='5':
        print(f"Average amount spent daily is: {average_daily_expense()}")
    elif choice=='6':
        edit_expense()
    elif choice == '7':
        print("Goodbye!!!!")
        break
    else:
        print("INVALID CHOICE!!!!")


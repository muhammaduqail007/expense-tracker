from analysis import total_amount,sort_expenses
from storage import delete_expense,add_expense,view_expenses,read_expense,edit_expense,write_expense
expenses = []
read_expense(expenses)
while True:

    print("\n=========Expense Tracker=========")
    print("1.Add Expense")
    print("2.Delete an expense")
    print("3.View Expenses")
    print("4.Total Amount")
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
        while True:
            if not expenses:
                print("No expenses found!!")
                break
            else:
                total_choice=input("View total : (1.Income, 2.Expense, 3.Net balance, r.return to menu): ").strip()
                if total_choice.lower() == 'r':
                    break
                elif total_choice == '1':
                    print(f"The Total Income Amount is: {total_amount(expenses,'1'):.2f}")
                elif total_choice == '2':
                    print(f"The Total Spent Amount is: {total_amount(expenses,'2'):.2f}")
                elif total_choice == '3':
                    print(f"The Net balance is: {total_amount(expenses,'3'):.2f}")
                else:
                    print("Invalid choice!!")

    elif choice=='5':
        edit_expense(expenses)
    elif choice=='6':
        if not expenses:
            print("No expenses found!!")
        else:
            sorted_expenses=sort_expenses(expenses)
            view_expenses(sorted_expenses)
    elif choice == '7':
        write_expense(expenses)
        print("Saving.....\nGoodbye!!!!")
        break
    else:
        print("INVALID CHOICE!!!!")


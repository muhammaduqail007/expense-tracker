import pandas as pd

def total_amount(expenses, choice):
    if not expenses:
        return 0.0
    data=pd.DataFrame(expenses)
    total = data.groupby('Type')['Amount'].sum()
    if choice == '1':
        return float(total.get('income',0.0))
                
    elif choice == '2':
        return float(total.get('expense',0.0))


    elif choice == '3':
        return float(total.get('income',0.0)) - float(total.get('expense',0.0))
    else:
        print("INvalid choice!!")



def sort_expenses(expenses):
    if not expenses:
        print("No expenses found!!")
    else:
        while(True):    
            choice=input("Select Sort Order (1.Ascending), (2.Descending): ").strip()
            if choice == '1':
                sort = sorted(expenses, key=lambda expense: expense['Amount'], reverse=False)
                return sort
            elif choice == '2':
                sort = sorted(expenses, key=lambda expense: expense['Amount'], reverse=True)
                return sort
            else:
                print("Invalid Choice!.Try again: ")









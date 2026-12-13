import pandas as pd

def total_expenses(expenses):
    if not expenses:
        return 0.0
    else:
        data=pd.DataFrame(expenses)
        return float(data['Amount'].sum())


def sort_expenses(expenses):
    if not expenses:
        print("No expenses found!!")
    else:
        while(True):    
            choice=input("Select Sort Order (1.Ascending), (2.Descending): ").strip()
            if choice=='1':
                sort = sorted(expenses, key=lambda expense: expense['Amount'], reverse=False)
                return sort
            elif choice=='2':
                sort = sorted(expenses, key=lambda expense: expense['Amount'], reverse=True)
                return sort
            else:
                print("Invalid Choice!.Try again: ")









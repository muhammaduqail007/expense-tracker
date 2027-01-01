import csv
from utils import get_amount,get_date,get_text,get_type


def delete_expense(expenses):
    if not expenses:
        print("No expenses found!!")
        return
    while expenses:
        view_expenses(expenses)
        row_index=input("Enter index of expense you want to delete: (or r to return): ")
        if(row_index).strip().lower()=='r':
            break
        else:

            try:
                row_index=int(row_index)
                if row_index <0 or row_index>=len(expenses):
                    print("Index not found!!")
                else:
                    expenses.pop(row_index)
                    write_expense(expenses)
                    print("Expense deleted")
                
            except ValueError:
                print("Please enter a valid number!!")

def add_expense(expenses):
    while True:
            am = get_amount()
            cat = get_text("Enter Category: ")
            des = get_text("Enter Description: ")
            dat = get_date()
            typ = get_type()
            expense = {"Amount":am,
                    "Category":cat,
                    "Description":des,
                    "Date":dat,
                    "Type":typ}
            expenses.append(expense)
            write_expense(expenses)
            print("EXPENSE ADDED!!")
            choice=input("Press Enter key to continue or 'r' to return to menu: ")
            if choice.lower().strip()=='r':
                break




def view_expenses(expenses):
    if not expenses:
        print("No expenses found!!")
    else:
        print("\n=======Expense List=======")
        print(f"{'Index':<6} | {'Amount':<10} | {'Category':<15} | {'Description':<20} | {'Date':<12} | {'Type':<12}")
        for index, expense in enumerate(expenses):
            print(f"{index:<6} | {expense['Amount']:<10} | {expense['Category']:<15} | {expense['Description']:<20} | {expense['Date']:<12} | {expense['Type']:<12}")

def edit_expense(expenses):
    if not expenses:
        print("No expenses found!!")
        return
    while True:
        view_expenses(expenses)
        row_index=input("Enter index of expense you want to edit (or r to return): ")
        if(row_index).strip().lower()=='r':
            break    
        try:
            row_index=int(row_index)
            if row_index <0 or row_index>=len(expenses):
                print("Index not found!!")
            else:
                expenses[row_index]['Amount']=get_amount()
                expenses[row_index]['Category']=get_text("Enter the category: ")
                expenses[row_index]['Description']=get_text("Enter the description: ")
                expenses[row_index]['Date']=get_date()
                expenses[row_index]['Type']=get_type()
                write_expense(expenses)
                print("Expense edited successfully")
        except ValueError:
            print("Please enter a valid number!!!")


def write_expense(expenses):
    with open('expenses.csv', 'w', newline='', encoding='utf-8') as csvf:
        headers = ['Amount','Category','Description','Date','Type']
        wrt = csv.DictWriter(csvf,fieldnames=headers)
        wrt.writeheader()
        wrt.writerows(expenses)

def read_expense(expenses):
    headers = {'Amount','Category','Description','Date','Type'}
    skipped=0
    try:
        with open('expenses.csv', 'r', newline='', encoding='utf-8') as csvf:
            reader = csv.DictReader(csvf)
            if reader.fieldnames is None:
                print("\nWarning!! No headers found")
                return
            if set(reader.fieldnames) != headers:
                print("\nWarning!! Invalid CSV headers.Fix before Overwriting.")
                return
            for row in reader:
                if None in row:
                    skipped+=1
                    continue
                for key in row:
                    row[key] = (row[key] or "").strip()
                if not all(row.values()):
                    skipped+=1
                    continue
                try:
                    row['Amount'] = float(row['Amount'])
                except ValueError:
                    skipped+=1
                    continue
                row['Type'] = row['Type'].lower()
                if row['Type'] not in ('income','expense'):
                    skipped+=1
                    continue
                expenses.append(row)
        if skipped:
            print(f"\nWarning!! Skipped {skipped} invalid rows.")
    except FileNotFoundError:
        pass







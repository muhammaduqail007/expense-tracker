import csv
from utils import get_amount,get_date,get_text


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
            expense = {"Amount":am,
                    "Category":cat,
                    "Description":des,
                    "Date":dat}
            expenses.append(expense)
            write_expense(expenses)
            print("EXPENSE ADDED!!")
            choice=input("Press any key to continue or 'r' to return to menu: ")
            if choice.lower().strip()=='r':
                break




def view_expenses(expenses):
    if not expenses:
        print("No expenses found!!")
    else:
        print("\n=======Expense List=======")
        print(f"{'Index':<6}{'Amount':>10}{'Category':>15}{'Description':>20}{'Date':>10}")
        for index,expense in enumerate(expenses):
            print(f"{index:<6}|{expense['Amount']:>10}|{expense['Category']:>15}|{expense['Description']:>20}|{expense['Date']:>10}")

def edit_expense(expenses):
    if not expenses:
        print("No expenses Found!!")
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
                write_expense(expenses)
                print("Expense edited successfully")
        except ValueError:
            print("Please enter a valid number!!!")


def write_expense(expenses):
    with open('expenses.csv', 'w', newline='', encoding='utf-8') as csvf:
        headers = ['Amount','Category','Description','Date']
        wrt = csv.DictWriter(csvf,fieldnames=headers)
        wrt.writeheader()
        wrt.writerows(expenses)

def read_expense(expenses):
    try:
        with open('expenses.csv', 'r', newline='', encoding='utf-8') as csvf:
            reader = csv.DictReader(csvf)
            for row in reader:
                row['Amount'] = float(row['Amount'])
                expenses.append(row)
    except FileNotFoundError:
        pass







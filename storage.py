import pandas as pd
import csv
from utils import get_amount,get_date,get_text,write_expense,read_expense


def delete_expense():
    data=pd.read_csv('expenses.csv')
    while True:
        row_index=input("Enter index of expense you want to delete: (or r to return): ")
        if(row_index)=='r':
            break
        else:

            try:
                row_index=int(row_index)
                if row_index not in data.index:
                    print("Index not found!!")
                else:
                    data=data.drop(index=row_index).reset_index(drop=True)
                    data.to_csv('expenses.csv',index=False)
                    print("Expense deleted ")
                
            except ValueError:
                print("Please enter a valid number!! ")

def add_expense(expenses):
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




def view_expenses():
    data=pd.read_csv('expenses.csv')
    print(data)

def edit_expense():
    data=pd.read_csv('expenses.csv')
    row_index=input("Enter index of expense you want to edit: ")
    try:
        row_index=int(row_index)
        if row_index not in data.index:
            print("Index not found!!")
        else:
            data.loc[row_index,"Amount"]=get_amount()
            data.loc[row_index,"Category"]=get_text("Enter the category")
            data.loc[row_index,"Description"]=get_text("Enter the description")
            data.loc[row_index,"Date"]=get_date()
            data.to_csv('expenses.csv',index=False)
            print("Expense edited succesfully")


    except ValueError:
        print("Please enter a valid number!!!")







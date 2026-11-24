import pandas as pd

def total_expenses():
    data=pd.read_csv('expenses.csv')
    return data['Amount'].sum()

def average_daily_expense():
    data=pd.read_csv('expenses.csv')
    return data['Amount'].mean()









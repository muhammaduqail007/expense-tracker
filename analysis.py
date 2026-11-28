import pandas as pd

def total_expenses():
    data=pd.read_csv('expenses.csv')
    return data['Amount'].sum()









from datetime import datetime
import math

def get_amount():
    while True:
        amount = input("Enter the amount: ")
        try:
            amount=float(amount)
            if amount>=0.01 and math.isfinite(amount):
                return round(amount, 2)
            else:
                print("Please Enter a valid positive number.")
        except ValueError:
            print("Please enter a valid amount")





def get_text(text):
    while True:
        value = input(text).strip()
        if value:
            return value
        else:
            print("Empty input not accepted!!!Try again")



def get_date():
    while True:
        dat = input("Enter date (YYYY-MM-DD) or Press Enter for today: ").strip()
        if not dat:
            return datetime.today().strftime("%Y-%m-%d")
        else:
            try:
                date = datetime.strptime(dat, "%Y-%m-%d")
                return date.strftime("%Y-%m-%d")
            except ValueError:
                print("Please enter valid date according to given format!")


def get_type():
    while True:
        transaction = get_text("Enter Transaction type (Income or Expense): ").lower()
        if transaction == 'income' or transaction == 'expense':
            return transaction
        else:
            print("Please enter a valid transaction type!")
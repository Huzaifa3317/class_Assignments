from utilities import generate_account_number,format_currency
def create_account():
    Name=input("Enter Person Name")
    Account_num=generate_account_number()
    balance=50000
    return Name,Account_num,balance
def check_balance(balance):
    Balance=format_currency(balance)
    return Balance
def display_account_info(Name,Account_num,balance):
    print(f"Account Holder Name: {Name}")
    print(f"Account No: {Account_num}")
    print(f"Balance: {format_currency(balance)}")

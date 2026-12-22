from utilities import validate_amount,format_currency
def deposit_money(balance):
    Deposit=int(input("Enter Amount you want to Deposit"))
    if validate_amount(Deposit)==True:
        balance+=Deposit
        return balance
    else:
        print("Invalid Amount Entered")
        return balance
def withdraw_money(balance):
    withdraw=int(input("Enter Amount you want to withdraw"))
    if validate_amount(withdraw)==True:
        if withdraw<=balance:
            print(f"Successfully Withdrawn {withdraw}")
            balance-=withdraw
            return balance
        else:
            print("Your balance is less than withdraw Amount")
            return balance
    else:
        print("You entered invalid Withdraw Amount")
        return balance
def record_transactions(Account_num,transaction_type,amount,balance):
    with open("transactions.txt","a+") as file:
        file.write(f"Account Num: {Account_num}\n")
        file.write(f"Transaction Type: {transaction_type}\n")
        file.write(f"Amount: {format_currency(amount)}\n")
        file.write(f"Updated Balance: {format_currency(balance)}\n")
        file.write(f"--------------------------------\n")
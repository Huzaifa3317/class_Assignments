from account import create_account,check_balance,display_account_info
from transactions import deposit_money,withdraw_money,record_transactions
Name=None
Account_num=None
balance=0
while True:
    print("===== Banking System =======")
    print("""
1. Create Account
2. Check Balance
3. Deposit Money
4. Withdraw Money
5. Display Account Information
6. Exit  
    """)
    opt=int(input("Enter An option"))
    if opt==1:
        Name,Account_num,balance=create_account()
        print("Account Created Successfully")
    elif opt==2:
        if Account_num is not None:
            Balance=check_balance(balance)
            print(f"Account Balance is {Balance}")
        else:
            print("create An Account First")
    elif opt==3:
        oldbalance=balance
        balance=deposit_money(balance)
        if balance>oldbalance:
            Depositt=balance-oldbalance
            record_transactions(Account_num, "Deposit", Depositt, balance)
    elif opt==4:
        oldbalance=balance
        balance=withdraw_money(balance)
        if balance<oldbalance:
            Withdraww=oldbalance-balance
            record_transactions(Account_num, "Withdraw",Withdraww, balance)
    elif opt==5:
        if Account_num is not None:
          display_account_info(Name,Account_num,balance)
        else:
            print("Create An Account First")
    elif opt==6:
        print("Thank You for using this Banking System.")
        break
    else:
        print("Invalid Option Entered")


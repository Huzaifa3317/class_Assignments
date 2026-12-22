import random
def generate_account_number():
    account_num=random.randint(100000,999999)
    return account_num
def format_currency(Amount):
    format_amount=f"Rs{Amount:,.2f}"
    return format_amount
def validate_amount(Amount):
    if Amount>0:
        return True
    else:
        return False

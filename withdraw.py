import account

def withdraw_money(amount):
    if amount <= account.balance:
        account.balance -= amount
        account.transactions.append(f"Withdraw ₹{amount}")
        return True
    else:
        return False
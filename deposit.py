import account

def deposit_money(amount):
    account.balance += amount
    account.transactions.append(f"Deposited ₹{amount}")
from deposit import deposit_money
from withdraw import withdraw_money
from balance import show_balance
from statement import show_statement

while True:
    print("\n--- ATM Menu ---")
    print("1. Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Statement")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        print("Balance:", show_balance())

    elif choice == '2':
        amt = float(input("Enter amount: "))
        deposit_money(amt)
        print("Money deposited")

    elif choice == '3':
        amt = float(input("Enter amount: "))
        if withdraw_money(amt):
            print("Money withdrawn")
        else:
            print("Not enough balance")

    elif choice == '4':
        print("Transactions:")
        for t in show_statement():
            print(t)

    elif choice == '5':
        break

    else:
        print("Invalid choice")
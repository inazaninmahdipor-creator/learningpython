account_balance = 1000000


def show_balance(balance):
    print("Balance:", balance)


def withdraw_money(balance):
    amount = int(input("Withdraw amount: "))
    if 0 < amount <= balance:
        new_balance = balance - amount
        print("Done. New balance:", new_balance)
        return new_balance
    else:
        print("Invalid amount!")
        return balance


def deposit_money(balance):
    amount = int(input("Deposit amount: "))
    if amount > 0:
        new_balance = balance + amount
        print("Done. New balance:", new_balance)
        return new_balance
    else:
        print("Invalid amount!")
        return balance


def main():
    global account_balance

    while True:
        print("\n--- ATM ---")
        print("1. Balance")
        print("2. Withdraw")
        print("3. Deposit")
        print("4. Exit")

        try:
            choice = int(input("Choose: "))

            if choice == 1:
                show_balance(account_balance)
            elif choice == 2:
                account_balance = withdraw_money(account_balance)
            elif choice == 3:
                account_balance = deposit_money(account_balance)
            elif choice == 4:
                print("Goodbye!")
                break
            else:
                print("Wrong choice!")
        except ValueError:
            print("Error: Enter a number.")


if __name__ == "__main__":
    main()

balance = 1000.0


def read_amount(prompt):
    """Ask for a positive amount until the user enters a valid number."""
    while True:
        try:
            amount = float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")
            continue
        if amount <= 0:
            print("The amount must be greater than zero.")
            continue
        return amount


while True:
    print("\nChoose a transaction:")
    print("1. Check Balance")
    print("2. Withdraw Money")
    print("3. Deposit Money")
    print("4. Exit")

    option = input("Enter the transaction (1/2/3/4): ").strip()

    if option == "1":
        print(f"Your balance is {balance:.2f}")

    elif option == "2":
        withdraw = read_amount("Enter amount to withdraw: ")
        if withdraw <= balance:
            balance -= withdraw
            print("Success!")
            print(f"Your new balance is {balance:.2f}")
        else:
            print("Insufficient balance.")

    elif option == "3":
        deposit = read_amount("Enter amount to deposit: ")
        balance += deposit
        print("Success!")
        print(f"Your new balance is {balance:.2f}")

    elif option == "4":
        print("Thanks for choosing us!")
        break

    else:
        print("Invalid option. Please choose 1, 2, 3 or 4.")

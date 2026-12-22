# ATM Machine 🏧

A simple console-based ATM simulation: check your balance, withdraw money and deposit money. The account starts with a balance of 1000.

## 📌 What you'll learn
- Menu-driven programs with a `while True` loop
- `if` / `elif` / `else` decisions
- Updating a variable (the balance) as the program runs
- Validating user input with `try` / `except`

## 📌 Requirements
- Python 3.10+ (standard library only)

## 📌 How to run
```bash
cd "ATM Machine"
python "ATM machine.py"
```

## 📌 Example
```
Choose a transaction:
1. Check Balance
2. Withdraw Money
3. Deposit Money
4. Exit
Enter the transaction (1/2/3/4): 2
Enter amount to withdraw: 250
Success!
Your new balance is 750.00

Choose a transaction:
...
Enter the transaction (1/2/3/4): 3
Enter amount to deposit: 100
Success!
Your new balance is 850.00
```

## 📌 How it works
- `read_amount()` keeps asking until you enter a positive number, so typing letters or a negative amount doesn't crash the program.
- A withdrawal is allowed when the amount is **less than or equal to** the balance, and the balance is updated after every withdrawal or deposit.
- Choosing `4` ends the loop with `break`.

## 📌 Ideas to extend
- Ask for a PIN before showing the menu (allow 3 attempts)
- Save the balance to a file so it's remembered next time
- Keep a mini statement of the last 5 transactions

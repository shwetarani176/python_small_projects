balance = 5000

def check_balance():
    print("Your balance is:", balance)

def deposit():
    global balance
    amount = int(input("Enter amount to deposit: "))
    balance += amount
    print("Deposit successful!")

def withdraw():
    global balance
    amount = int(input("Enter amount to withdraw: "))
    if amount <= balance:
        balance -= amount
        print("Please collect your cash.")
    else:
        print("Insufficient balance!")

while True:
    print("\n1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        check_balance()
    elif choice == "2":
        deposit()
    elif choice == "3":
        withdraw()
    elif choice == "4":
        print("Thank you for using ATM!")
        break
    else:
        print("Invalid choice!")
'''
Simple ATM Simulation


Features:- Check balance
- Deposit money
Functions

while loop

if-else

global keyword
- Withdraw money- Exit
'''
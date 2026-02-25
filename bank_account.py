import random
import os

class BankAccount:

    def __init__(self, username, accountType, balance=0):
        self.username = username
        self.accountType = accountType
        self.balance = balance
        
        # Generate random account ID
        self.userID = random.randint(10000, 99999)
        
        # Create statement file name
        self.filename = f"{self.username}_{self.accountType}_{self.userID}.txt"
        
        # Create statement file
        with open(self.filename, "w") as file:
            file.write("Transaction History\n")
            file.write("--------------------\n")

    # Deposit function
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            with open(self.filename, "a") as file:
                file.write(f"Deposited: ${amount}\n")
        else:
            print("Invalid deposit amount")

    # Withdraw function
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds")
        elif amount <= 0:
            print("Invalid withdrawal amount")
        else:
            self.balance -= amount
            with open(self.filename, "a") as file:
                file.write(f"Withdrawn: ${amount}\n")

    # Get balance
    def get_balance(self):
        return self.balance

    # Get user ID
    def get_userID(self):
        return self.userID

    # Get username
    def get_username(self):
        return self.username

    # Get account type
    def get_accountType(self):
        return self.accountType

    # Get transaction history
    def get_transaction_history(self):
        with open(self.filename, "r") as file:
            return file.read()
# -----------------------
# Testing the class
# -----------------------
account1 = BankAccount("Setareh", "checking")
account2 = BankAccount("Ali", "saving", 500)

account1.deposit(200)
account1.withdraw(50)

account2.withdraw(100)

print(account1.get_balance())
print(account2.get_balance())

print(account1.get_transaction_history())

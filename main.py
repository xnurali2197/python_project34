class BankAccount:
    def __init__(self, account_number, account_name, balance=0):
        self.account_number = account_number
        self.account_name = account_name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount}. Current balance is {self.balance}")
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew {amount}. Current balance is {self.balance}")
        else:
            print("Invalid withdrawal amount")

    def check_balance(self):
        print(f"Current balance is {self.balance}")

    def transfer(self, amount, recipient_account):
        if 0 < amount <= self.balance:
            self.balance -= amount
            recipient_account.balance += amount
            print(f"Transferred {amount} to {recipient_account.account_name}. Current balance is {self.balance}")
        else:
            print("Invalid transfer amount")

class SavingsAccount(BankAccount):
    def __init__(self, account_number, account_name, balance=0, interest_rate=0.05):
        super().__init__(account_number, account_name, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        print(f"Added interest of {interest}. Current balance is {self.balance}")

class CheckingAccount(BankAccount):
    def __init__(self, account_number, account_name, balance=0, overdraft_limit=1000):
        super().__init__(account_number, account_name, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if 0 < amount <= self.balance + self.overdraft_limit:
            self.balance -= amount
            print(f"Withdrew {amount}. Current balance is {self.balance}")
        else:
            print("Invalid withdrawal amount")

class Customer:
    def __init__(self, customer_name, customer_address):
        self.customer_name = customer_name
        self.customer_address = customer_address
        self.accounts = []

    def add_account(self, account):
        self.accounts.append(account)

    def view_accounts(self):
        for account in self.accounts:
            print(f"Account Number: {account.account_number}, Account Name: {account.account_name}, Balance: {account.balance}")

customer1 = Customer("John Doe", "123 Main St")
account1 = BankAccount("12345", "John Doe", 1000)
account2 = SavingsAccount("67890", "John Doe Savings", 500)
account3 = CheckingAccount("34567", "John Doe Checking", 2000)

customer1.add_account(account1)
customer1.add_account(account2)
customer1.add_account(account3)

customer1.view_accounts()

account1.deposit(500)
account1.withdraw(200)
account1.check_balance()

account2.add_interest()
account2.check_balance()

account3.withdraw(1500)
account3.check_balance()

account1.transfer(300, account2)
account1.check_balance()
account2.check_balance()
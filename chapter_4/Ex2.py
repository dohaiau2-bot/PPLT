class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.__balance = balance  # Private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Successfully deposited ${amount}. New balance: ${self.__balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Successfully withdrew ${amount}. Remaining balance: ${self.__balance}")
        else:
            print("Withdrawal failed: Insufficient funds or invalid amount.")

    def get_balance(self):
        return self.__balance

# Testing the logic
my_account = BankAccount("John Doe", 500)
my_account.deposit(200)
my_account.withdraw(100)
my_account.withdraw(1000)  # Should trigger failure
print(f"Final balance for {my_account.account_holder}: ${my_account.get_balance()}")
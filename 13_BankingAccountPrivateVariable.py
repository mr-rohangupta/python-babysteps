class BankAccount:

    def __init__(self, accountnumber, balance):
        self.__accountnumber = accountnumber  # private
        self.__balance = balance  # private

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        return self.__balance

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return self.__balance

    def get_balance(self):
        return self.__balance


account = BankAccount("125456", 102512)

try:
    account.__balance += 500  # X Attribute Error
except AttributeError:
    print("Direct Access to Private Variable Failed")

# Accesing using methods
print("Your account balance is:", account.get_balance())

account.deposit(12)
print("Your account balance after deposit", account.get_balance())

account.withdraw(500)
print("Your account balance after withdrawl ", account.get_balance())

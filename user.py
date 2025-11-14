class User:
    def __init__(self, username, pin, account_balance):
        self.__username = username
        self.__pin = pin
        self.__account_balance = account_balance

    def get_username(self):
        return self.__username

    def get_pin(self):
        return self.__pin

    def get_account_balance(self):
        return self.__account_balance

    def set_pin(self, pin):
        self.__pin = pin

    def withdraw(self, amount):
        self.__account_balance -= amount

    def deposit(self, amount):
        self.__account_balance += amount




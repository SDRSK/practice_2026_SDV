class BankAccount:
    def __init__(self, balance=0):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Недостатньо коштів або неправильна сума!")

    def get_balance(self):
        return self.__balance

acc = BankAccount(100)
acc.deposit(50)
acc.withdraw(30)
print("Баланс:", acc.get_balance())
acc.__balance = 1000  # не змінює приватну змінну
print("Баланс після прямої зміни:", acc.get_balance())
print("Програма для керування банківським рахунком.")
class Account:

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def __str__(self):
        return (
            f"Account owner:   {self.owner}\n"
            f"Account balance: ${self.balance}"
        )

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive!")
        else:
            self.balance += amount
            print("Deposit Accepted")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive!")
        elif amount > self.balance:
            print("Funds Unavailable!")
        else:
            self.balance -= amount
            print("Withdrawal Accepted")


# 1. Создаём банковский счёт
acct1 = Account('Jose', 100)

# 2. Выводим информацию о счёте
print(acct1)

# 3. Выводим владельца
print(acct1.owner)

# 4. Выводим баланс
print(acct1.balance)

# 5. Пополняем счёт
acct1.deposit(50)

# 6. Снимаем деньги
acct1.withdraw(75)

# 7. Пытаемся снять больше доступного баланса
acct1.withdraw(500)

# 8. Проверяем итоговый баланс
print("Final balance:", acct1.balance)
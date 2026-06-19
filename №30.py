class Logger:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Logger, cls).__new__(cls)
        return cls._instance

    def log(self, message):
        print(f"[LOG] {message}")


class BankAccount:
    def __init__(self, accountNumber, balance=0):
        self.accountNumber = accountNumber
        self.balance = balance
        self.logger = Logger()

    def deposit(self, amount):
        self.balance += amount
        self.logger.log(
            f"Рахунок {self.accountNumber}: поповнення на {amount}. Баланс: {self.balance}"
        )

    def withdraw(self, amount):
        if amount > self.balance:
            self.logger.log(
                f"Рахунок {self.accountNumber}: невдала спроба зняття {amount}"
            )
            raise Exception("Недостатньо коштів на рахунку")

        self.balance -= amount
        self.logger.log(
            f"Рахунок {self.accountNumber}: зняття {amount}. Баланс: {self.balance}"
        )


if __name__ == "__main__":
    account = BankAccount("UA123456789", 1000)

    account.deposit(500)

    try:
        account.withdraw(200)
        account.withdraw(2000)
    except Exception as e:
        print("Помилка:", e)

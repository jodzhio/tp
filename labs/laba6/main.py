import logging

class BankAccount:
    def __init__(self, account_number: str, balance: float = 0.0, logger: logging.Logger | None = None):
        if balance < 0:
            raise ValueError("Начальный баланс не может быть отрицательным")
        self._account_number = account_number
        self._balance = balance
        self._logger = logger if logger is not None else logging.getLogger(__name__)

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        self._balance += amount
        self._logger.info("Счёт %s: пополнение на %s", self._account_number, amount)

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        self._logger.info("Счёт %s: снятие %s", self._account_number, amount)

    def get_balance(self) -> float:
        return self._balance

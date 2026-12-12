import logging
import unittest
from unittest.mock import MagicMock, call

from main import BankAccount

class TestBankAccount(unittest.TestCase):
    def setUp(self):
        self.logger = MagicMock(spec=logging.Logger)
        self.account = BankAccount("12345", 100.0, self.logger)

    def test_create_with_default_balance(self):
        account = BankAccount("12345")

        self.assertEqual(account.get_balance(), 0.0)

    def test_create_with_initial_balance(self):
        self.assertEqual(self.account.get_balance(), 100.0)
        self.logger.info.assert_not_called()

    def test_create_with_negative_balance(self):
        with self.assertRaisesRegex(ValueError, "Начальный баланс не может быть отрицательным"):
            BankAccount("12345", -100.0, self.logger)

        self.logger.info.assert_not_called()

    def test_deposit(self):
        self.account.deposit(50.0)

        self.assertEqual(self.account.get_balance(), 150.0)
        self.logger.info.assert_called_once_with("Счёт %s: пополнение на %s", "12345", 50.0)

    def test_deposit_invalid_amount(self):
        for amount in (0, -50.0):
            with self.subTest(amount=amount):
                with self.assertRaisesRegex(ValueError, "Сумма должна быть положительной"):
                    self.account.deposit(amount)

                self.assertEqual(self.account.get_balance(), 100.0)
                self.logger.info.assert_not_called()

    def test_withdraw(self):
        self.account.withdraw(30.0)

        self.assertEqual(self.account.get_balance(), 70.0)
        self.logger.info.assert_called_once_with("Счёт %s: снятие %s", "12345", 30.0)

    def test_withdraw_full_balance(self):
        self.account.withdraw(100.0)

        self.assertEqual(self.account.get_balance(), 0.0)
        self.logger.info.assert_called_once_with("Счёт %s: снятие %s", "12345", 100.0)

    def test_withdraw_insufficient_funds(self):
        with self.assertRaisesRegex(ValueError, "^Insufficient funds$"):
            self.account.withdraw(150.0)

        self.assertEqual(self.account.get_balance(), 100.0)
        self.logger.info.assert_not_called()

    def test_withdraw_invalid_amount(self):
        for amount in (0, -30.0):
            with self.subTest(amount=amount):
                with self.assertRaisesRegex(ValueError, "Сумма должна быть положительной"):
                    self.account.withdraw(amount)

                self.assertEqual(self.account.get_balance(), 100.0)
                self.logger.info.assert_not_called()

    def test_balance_after_operations(self):
        self.account.deposit(50.0)
        self.account.withdraw(30.0)
        self.account.deposit(20.0)

        self.assertEqual(self.account.get_balance(), 140.0)
        self.assertEqual(self.logger.info.call_args_list, [
            call("Счёт %s: пополнение на %s", "12345", 50.0),
            call("Счёт %s: снятие %s", "12345", 30.0),
            call("Счёт %s: пополнение на %s", "12345", 20.0),
        ])

    def test_accounts_have_independent_balances(self):
        other = BankAccount("67890", 200.0, self.logger)

        self.account.deposit(50.0)

        self.assertEqual(self.account.get_balance(), 150.0)
        self.assertEqual(other.get_balance(), 200.0)

if __name__ == "__main__":
    unittest.main()

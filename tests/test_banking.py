import unittest
from banking.models import SavingsAccount, CurrentAccount
from banking.services import Bank


class BankingTests(unittest.TestCase):
    def test_savings_deposit_and_withdraw(self):
        account = SavingsAccount("1001", "Asha", 1000)
        account.deposit(250)
        self.assertEqual(str(account.balance), "1250")
        account.withdraw(300)
        self.assertEqual(str(account.balance), "950")

    def test_savings_minimum_balance(self):
        account = SavingsAccount("1002", "Ravi", 1000)
        with self.assertRaises(ValueError):
            account.withdraw(600)

    def test_current_overdraft(self):
        account = CurrentAccount("1003", "Maya", 500, 1000)
        account.withdraw(1200)
        self.assertEqual(str(account.balance), "-700")

    def test_bank_creates_and_finds_account(self):
        bank = Bank()
        account = bank.create_account("Neha", "savings", 500)
        self.assertEqual(bank.get_account(account.account_number), account)

    def test_transaction_history(self):
        account = SavingsAccount("1004", "Dev", 500)
        account.deposit(100)
        self.assertEqual(len(account.transaction_history()), 2)


if __name__ == "__main__":
    unittest.main()

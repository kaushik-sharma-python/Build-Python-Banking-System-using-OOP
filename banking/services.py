from typing import Dict
from .models import Account, SavingsAccount, CurrentAccount


class Bank:
    """Manages accounts and coordinates banking operations."""

    def __init__(self, name="Python Banking System"):
        self.name = name
        self._accounts: Dict[str, Account] = {}
        self._next_account_number = 1001

    def create_account(self, holder_name: str, account_type="savings", opening_balance=500):
        account_number = str(self._next_account_number)
        self._next_account_number += 1

        account_type = account_type.lower()
        if account_type == "savings":
            account = SavingsAccount(account_number, holder_name, opening_balance)
        elif account_type == "current":
            account = CurrentAccount(account_number, holder_name, opening_balance)
        else:
            raise ValueError("Account type must be 'savings' or 'current'.")

        self._accounts[account_number] = account
        return account

    def get_account(self, account_number: str) -> Account:
        account = self._accounts.get(str(account_number))
        if account is None:
            raise ValueError("Account not found.")
        return account

    def deposit(self, account_number, amount):
        return self.get_account(account_number).deposit(amount)

    def withdraw(self, account_number, amount):
        # Polymorphism: the account object chooses its own withdrawal rule.
        return self.get_account(account_number).withdraw(amount)

    def list_accounts(self):
        return list(self._accounts.values())

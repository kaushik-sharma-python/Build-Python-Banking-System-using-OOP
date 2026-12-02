from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from typing import List


@dataclass(frozen=True)
class Transaction:
    transaction_type: str
    amount: Decimal
    balance_after: Decimal
    timestamp: str
    note: str = ""

    def __str__(self) -> str:
        return (
            f"{self.timestamp} | {self.transaction_type:<10} | "
            f"₹{self.amount:.2f} | Balance: ₹{self.balance_after:.2f} | {self.note}"
        )


class Account(ABC):
    """Abstract base class for all bank accounts."""

    def __init__(self, account_number: str, holder_name: str, opening_balance=Decimal("0.00")):
        opening_balance = Decimal(str(opening_balance))
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")

        self.account_number = account_number
        self.holder_name = holder_name
        self.__balance = opening_balance
        self._transactions: List[Transaction] = []

        if opening_balance > 0:
            self._record("OPENING", opening_balance, "Opening deposit")

    @property
    def balance(self) -> Decimal:
        """Read-only access to the private balance."""
        return self.__balance

    def _record(self, transaction_type: str, amount: Decimal, note: str = "") -> None:
        self._transactions.append(
            Transaction(
                transaction_type=transaction_type,
                amount=amount,
                balance_after=self.__balance,
                timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                note=note,
            )
        )

    def deposit(self, amount, note="Cash deposit") -> Decimal:
        amount = Decimal(str(amount))
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")
        self.__balance += amount
        self._record("DEPOSIT", amount, note)
        return self.__balance

    @abstractmethod
    def withdraw(self, amount) -> Decimal:
        """Each account type implements its own withdrawal policy."""

    def _complete_withdrawal(self, amount: Decimal, note="Cash withdrawal") -> Decimal:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if amount > self.__balance:
            raise ValueError("Insufficient funds.")
        self.__balance -= amount
        self._record("WITHDRAW", amount, note)
        return self.__balance

    def _current_withdrawal(self, amount: Decimal) -> None:
        """Protected helper for current accounts with an overdraft facility."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        self.__balance -= amount
        self._record("WITHDRAW", amount, "Current account withdrawal")

    def transaction_history(self) -> List[Transaction]:
        return self._transactions.copy()

    def account_summary(self) -> str:
        return (
            f"Account: {self.account_number}\n"
            f"Holder: {self.holder_name}\n"
            f"Type: {self.__class__.__name__}\n"
            f"Balance: ₹{self.balance:.2f}"
        )


class SavingsAccount(Account):
    """Savings account with a minimum balance requirement."""

    def __init__(self, account_number, holder_name, opening_balance=Decimal("0.00"),
                 minimum_balance=Decimal("500.00")):
        self.minimum_balance = Decimal(str(minimum_balance))
        super().__init__(account_number, holder_name, opening_balance)
        if self.balance < self.minimum_balance:
            raise ValueError(f"Savings account requires at least ₹{self.minimum_balance:.2f}.")

    def withdraw(self, amount) -> Decimal:
        amount = Decimal(str(amount))
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if self.balance - amount < self.minimum_balance:
            raise ValueError("Withdrawal would break the minimum balance requirement.")
        return self._complete_withdrawal(amount)


class CurrentAccount(Account):
    """Current account that supports an agreed overdraft limit."""

    def __init__(self, account_number, holder_name, opening_balance=Decimal("0.00"),
                 overdraft_limit=Decimal("5000.00")):
        self.overdraft_limit = Decimal(str(overdraft_limit))
        super().__init__(account_number, holder_name, opening_balance)

    def withdraw(self, amount) -> Decimal:
        amount = Decimal(str(amount))
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if self.balance - amount < -self.overdraft_limit:
            raise ValueError("Overdraft limit exceeded.")
        # Current accounts can go below zero, so record the withdrawal directly.
        self._apply_current_withdrawal(amount)
        return self.balance

    def _apply_current_withdrawal(self, amount: Decimal) -> None:
        # Access the balance only through Account's protected helper where possible.
        self._current_withdrawal(amount)

from __future__ import annotations
from datetime import date
from typing import Dict, List, Tuple

Txn = Tuple[str, str, float, float] 

class Account:
    def __init__(self, account_id: str, owner: str):
        self.account_id = account_id
        self.owner = owner
        self.__balance: float = 0.0
        self._history: List[Txn] = []

    def _record(self, typ: str, amount: float) -> None:
        txn_date = date.today().isoformat()
        # Record: date, type, amount, balance_after
        self._history.append((txn_date, typ, amount, self.__balance))

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Amount must be positive.")
        self.__balance += amount
        self._record("DEPOSIT", amount)

    def get_balance(self) -> float:
        return self.__balance

    def _set_balance(self, new_balance: float) -> None:
        self.__balance = new_balance

    def withdraw(self, amount: float) -> None:
        raise NotImplementedError("Subclasses must implement withdraw.")

    def transfer(self, to: "Account", amount: float) -> None:
        if self is to:
            raise ValueError("Cannot transfer to the same account.")
        if amount <= 0:
            raise ValueError("Amount must be positive.")
        # Atomic transfer: if withdraw fails, deposit never happens
        self.withdraw(amount)
        to.deposit(amount)

    def statement(self) -> List[Txn]:
        return list(self._history)

class SavingsAccount(Account):
    def withdraw(self, amount: float) -> None:
        if self.get_balance() - amount < 0:
            raise ValueError("Savings cannot overdraft.")
        self._set_balance(self.get_balance() - amount)
        self._record("WITHDRAW", amount)

class CurrentAccount(Account):
    def __init__(self, account_id: str, owner: str, overdraft_limit: float = 5000.0):
        super().__init__(account_id, owner)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount: float) -> None:
        if self.get_balance() - amount < -self.overdraft_limit:
            raise ValueError("Overdraft limit exceeded.")
        self._set_balance(self.get_balance() - amount)
        self._record("WITHDRAW", amount)

class Bank:
    def __init__(self):
        self.accounts: Dict[str, Account] = {}

    def open_account(self, account: Account) -> None:
        if account.account_id in self.accounts:
            raise ValueError("Account ID already exists.")
        self.accounts[account.account_id] = account

    def get_account(self, account_id: str) -> Account:
        if account_id not in self.accounts:
            raise KeyError(f"Account {account_id} not found.")
        return self.accounts[account_id]
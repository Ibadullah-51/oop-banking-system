import unittest
from src.models import Bank, SavingsAccount, CurrentAccount

class TestBankingSystem(unittest.TestCase):
    def setUp(self):
        self.bank = Bank()
        self.s1 = SavingsAccount("S1", "Alice")
        self.c1 = CurrentAccount("C1", "Bob", 100.0)
        self.bank.open_account(self.s1)
        self.bank.open_account(self.c1)

    def test_savings_overdraft(self):
        with self.assertRaises(ValueError):
            self.s1.withdraw(50)

    def test_transfer_atomicity(self):
        self.s1.deposit(100)
        with self.assertRaises(ValueError):
            self.s1.transfer(self.c1, 500) # Should fail
        self.assertEqual(self.s1.get_balance(), 100) # Balance stayed same
        self.assertEqual(self.c1.get_balance(), 0)   # Didn't receive money
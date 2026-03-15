# Project 5: Mini Banking System (v8)

A robust Python-based banking backend demonstrating core Object-Oriented Programming (OOP) principles, including encapsulation, inheritance, polymorphism, and atomic transactions.

## 🚀 Features
*   **Account Types:** Supports both `SavingsAccount` (no overdrafts) and `CurrentAccount` (configurable overdraft limits).
*   **Atomic Transfers:** Ensures that if a withdrawal fails, the deposit into the destination account never occurs.
*   **Transaction History:** Every operation (Deposit, Withdraw) is logged with a timestamp and the resulting balance.
*   **Defensive Programming:** Validates all inputs to prevent negative amounts or duplicate account IDs.

## 📂 Project Structure
```text
mini-banking-system/
├── src/                # Business logic and account models
│   ├── __init__.py
│   └── models.py       
├── tests/              # Automated unit tests (10+ tests)
│   ├── __init__.py
│   └── test_bank.py    
├── cli.py              # Interactive command-line interface
└── README.md           # Documentation

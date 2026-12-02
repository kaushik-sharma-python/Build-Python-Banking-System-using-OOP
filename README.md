# Python Banking System

A command-line banking application built to practise Object-Oriented Programming (OOP) in Python.

## Features
- Create savings and current accounts
- Deposit and withdraw money
- Check account balances
- View transaction history
- List all accounts
- Validate invalid amounts and insufficient funds

## OOP concepts demonstrated
- **Classes and objects:** `Bank`, `Account`, `SavingsAccount`, `CurrentAccount`
- **Constructor:** `__init__()` initializes accounts and the bank
- **Encapsulation:** account balance is stored as a private attribute (`__balance`)
- **Inheritance:** savings and current accounts inherit from `Account`
- **Polymorphism:** each account implements its own `withdraw()` policy
- **Abstraction:** `Account` is an abstract base class with an abstract `withdraw()` method

## Project structure
```text
python_banking_system/
├── banking/
│   ├── __init__.py
│   ├── models.py
│   └── services.py
├── tests/
│   └── test_banking.py
├── main.py
└── README.md
```

## Requirements
- Python 3.9 or newer
- No external packages required

## Run the application
Open a terminal in this folder and run:

```bash
python3 main.py
```

## Run tests
```bash
python3 -m unittest discover -s tests -v
```

## Class diagram
```mermaid
classDiagram
    class Account {
        <<abstract>>
        -Decimal __balance
        +account_number
        +holder_name
        +balance
        +deposit(amount)
        +withdraw(amount)* 
        +transaction_history()
        +account_summary()
    }
    class SavingsAccount {
        +minimum_balance
        +withdraw(amount)
    }
    class CurrentAccount {
        +overdraft_limit
        +withdraw(amount)
    }
    class Transaction {
        +transaction_type
        +amount
        +balance_after
        +timestamp
        +note
    }
    class Bank {
        -Dict _accounts
        +create_account()
        +get_account()
        +deposit()
        +withdraw()
        +list_accounts()
    }
    Account <|-- SavingsAccount
    Account <|-- CurrentAccount
    Account "1" --> "*" Transaction
    Bank "1" o-- "*" Account
```

## Learning note
This is an educational project, not production banking software. A real banking application also needs secure authentication, persistent database storage, audit controls, concurrency handling, and regulatory safeguards.

from banking.services import Bank


def main():
    bank = Bank()
    print(f"=== Welcome to {bank.name} ===")

    while True:
        print("\n1. Create account\n2. Check balance\n3. Deposit\n4. Withdraw")
        print("5. Transaction history\n6. List accounts\n0. Exit")
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                name = input("Account holder name: ").strip()
                kind = input("Account type (savings/current): ").strip().lower()
                opening = input("Opening balance (₹): ").strip()
                account = bank.create_account(name, kind, opening)
                print(f"Account created! Your account number is {account.account_number}")

            elif choice == "2":
                account = bank.get_account(input("Account number: ").strip())
                print(account.account_summary())

            elif choice == "3":
                number = input("Account number: ").strip()
                amount = input("Deposit amount (₹): ").strip()
                print(f"New balance: ₹{bank.deposit(number, amount):.2f}")

            elif choice == "4":
                number = input("Account number: ").strip()
                amount = input("Withdrawal amount (₹): ").strip()
                print(f"New balance: ₹{bank.withdraw(number, amount):.2f}")

            elif choice == "5":
                account = bank.get_account(input("Account number: ").strip())
                history = account.transaction_history()
                if not history:
                    print("No transactions yet.")
                else:
                    for transaction in history:
                        print(transaction)

            elif choice == "6":
                accounts = bank.list_accounts()
                if not accounts:
                    print("No accounts created yet.")
                for account in accounts:
                    print(f"{account.account_number} | {account.holder_name} | "
                          f"{account.__class__.__name__} | ₹{account.balance:.2f}")

            elif choice == "0":
                print("Thank you for using Python Banking System!")
                break
            else:
                print("Invalid option. Please choose again.")

        except (ValueError, TypeError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()

from src.models import Bank, SavingsAccount, CurrentAccount

def main():
    bank = Bank()
    while True:
        print("\n--- Mini Bank Menu ---")
        print("1. Open Savings Account\n2. Open Current Account\n3. Deposit\n4. Withdraw\n5. Transfer\n6. Statement\n7. Exit")
        choice = input("Select: ")
        
        try:
            if choice == "1":
                id = input("ID: ")
                name = input("Name: ")
                bank.open_account(SavingsAccount(id, name))
            elif choice == "3":
                id = input("Account ID: ")
                amt = float(input("Amount: "))
                bank.get_account(id).deposit(amt)
            # ... (Add other menu options similarly)
            elif choice == "7":
                break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
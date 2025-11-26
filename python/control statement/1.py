balance = 100000

while True:
    choice = input("Enter your choice (debit/credit/stop): ").lower()

    if choice == "stop":
        print("Exiting... Final balance is", balance)
        break

    elif choice == "debit":
        n = int(input("Enter the amount to be debited: "))
        balance -= n
        print("Current balance is", balance)

    elif choice == "credit":
        n = int(input("Enter the amount to be credited: "))
        balance += n
        print("Current balance is", balance)

    else:
        print("Invalid choice, please enter debit, credit, or stop.")
balance=100000
while True:
   choice=str(input("enter your choice"))
   if choice=="stop":
       break
if choice=="debit":
    n=int(input("enter the ammount to be debited"))
    current_balance=balance-n
    print("current balance is",current_balance)
if choice=="credit":
    n = int(input("enter the ammount to be credited"))
    current_balance=balance+n
    print("current balance is",current_balance)
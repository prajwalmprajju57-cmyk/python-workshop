balance=10000
n=int(input("enter the ammount:"))
if n>balance:
    print("the ammount is greater than the balance")
elif n<balance:
    Newbalance=balance-n
    print("new balance is",Newbalance)
age=int(input("enter your age"))
def vote(age):
    if(age>18):
        print("eligible")

        vote(age)
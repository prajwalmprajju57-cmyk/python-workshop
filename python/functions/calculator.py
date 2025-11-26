def userinput():
    first_input = int(input("enter the first number: "))
    second_input = int(input("enter the second number: "))
    return first_input, second_input


def add(a=0, b=0):
    return a + b


def subtract(a=0, b=0):
    return a - b


def multiply(a=0, b=0):
    return a * b

print("welcome to calculator")
while True:
    print("select the choose:\n 1:add\n 2:subtract\n 3:multiply\n 4:exit")
    choice = int(input("enter the choice: "))
    if choice == 1:
        x,y = userinput()
        print(f"addition of the number: {add(x,y)}")

    elif choice == 2:
        x, y = userinput()
        print(f"substraction of the number:{substract(x,y)}")

    elif choice ==3:
        x, y = userinput()
        print(f"multiplication of the number:{multiply(x,y)}")

    elif choice == 4:
        print(exit)
        break
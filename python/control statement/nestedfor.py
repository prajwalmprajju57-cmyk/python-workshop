for i in range(1,7):
    for j in range(1,11):
        result=i*j
        print(f"{i}*{j}={result}")
        print()

n=[25,30,40,26,57,27]
print("odd numbers in the list are:")
for num in n:
    if num%2!=0:
        print(num)
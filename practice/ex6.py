factorial=int(input("Enter a number: "))

def factorial_calc(factorial):
    if factorial==0:
        return 1
    else:
        return factorial*factorial_calc(factorial-1)

print(factorial_calc(factorial))






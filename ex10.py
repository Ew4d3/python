number = int(input("Enter an integer (-1 to stop): "))
numList = []

while number != -1:
    numList.append(number)
    number = int(input("Enter an integer (-1 to stop): "))


if len(numList) == 0:
    print("No numbers were entered.")

else:
    largest = max(numList)
    smallest = min(numList)

    print("Largest so far:", largest)
    print("Smallest so far:", smallest)





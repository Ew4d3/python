fruits = input("Enter a list of fruits separated by commas: ").split(",")


new_fruit=input("Enter a fruit to add: ")
fruits.append(new_fruit)

fruits.pop(1)

print(fruits)
#Practice Problem: Write a function to return True if the first 
#and last number of a given list is the same. If the numbers are 
# different, return False.

#Exercise Purpose: This exercise introduces “Collection 
# Indexing” and “Boolean Flags.” Comparing data structure 
# boundaries is common in pattern matching and data integrity 
# checks.

#Given Input:

#numbers_x = [10, 20, 30, 40, 10]
#numbers_y = [75, 65, 35, 75, 30]
#Expected Output:

#Given list: [75, 65, 35, 75, 30] | result is False
#Given list: [10, 20, 30, 40, 10] | result is True

numbers_x = [10, 20, 30, 40, 10]
numbers_y = [75, 65, 35, 75, 30]

def check_first_last(numbers_x, numbers_y):
    if numbers_x[0] == numbers_x[-1]:
        result_x = True
    else:
        result_x = False

    if numbers_y[0] == numbers_y[-1]:
        result_y = True
    else:
        result_y = False

    return result_x, result_y

result_x, result_y = check_first_last(numbers_x, numbers_y)
print(f"Given list: {numbers_x} | result is {result_x}")
print(f"Given list: {numbers_y} | result is {result_y}")


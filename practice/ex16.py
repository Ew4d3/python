#Practice Problem: Write a program to check if a given number 
# is a palindrome (reads the same forwards and backwards).

#Exercise Purpose: This exercise introduces the idea of 
# “Reversing Logic.” Reversing a string is simple, but reversing
#  an integer takes some math, like using division and modulo,
#  or changing its type. This shows how data types can work 
# differently.

#Given Input:

#Case 1: number = 121
#Case 2: number = 125
#Expected Output:

#Number 125 is not palindrome number
#Number 121 is palindrome number


number1 = 121
number2 = 125

def is_palindrome(num):
    # Convert the number to string and check if it reads the same forwards and backwards
    return str(num) == str(num)[::-1] #::1 is a slicing technique that reverses the string 

print(f"Number {number1} is {'a palindrome' if is_palindrome(number1) else 'not a palindrome'} number")
print(f"Number {number2} is {'a palindrome' if is_palindrome(number2) else 'not a palindrome'} number")




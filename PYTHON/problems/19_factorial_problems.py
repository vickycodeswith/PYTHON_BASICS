# . Write a program to calculate the factorial of a given number using for loop.

n = int(input("Enter a number   "))

number = 1

for i in range (1 , n+1):
    number = number* i 

print(f"the factorial of {n} is {number}")
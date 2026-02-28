# Write a program to print multiplication table of a given number using for loop.

a = int(input("Enter a numbeer that you want to table: "))

for i in range (1,11):
    print(f"{a} X {i} = {a*i} ")

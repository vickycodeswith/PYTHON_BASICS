'''
8. Write a python function to print multiplication table of a given number.

'''

def mul(n):
    if n == 0:
        return 
    for i in range (1, 11):
        print(f"{n} X {i} = {n*i}")


n = int(input("Enter the Number : "))
mul(n)


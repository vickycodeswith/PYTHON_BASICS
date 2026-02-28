# 1. Write a program using functions to find greatest of three numbers.
def greatest(a,b,c):
    if(a>b and b>c):
        return a
    elif(b>c and b>a):
        return b
    elif(c>a and c>b):
        return c 
a = int(input("Enter the number1:"))
b = int(input("Enter the number2:"))
c = int(input("Enter the number3:"))

print("Greatest number is:", greatest(a, b, c))



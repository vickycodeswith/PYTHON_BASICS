#Write a program to find the greatest of four numbers entered by the user

a = int(input("Enter the first number : "))
b = int(input("Enter the second number : "))
c = int(input("Enter the third number :"))
d = int(input("Enter the fourth number :"))

if (a>b and a>c and a>d):
    print ("a is greater value" , a)
    
elif(b>a and b>c and b>d):
    print ("b is greater value" , b)

elif(c>a and c>b and c>d):
    print ("c is greater value" , c)

elif(d>a and d>c and d>b):
    print ("d is greater value" , d)

smallest = min(a, b, c, d)
print("The smallest number is:", smallest)







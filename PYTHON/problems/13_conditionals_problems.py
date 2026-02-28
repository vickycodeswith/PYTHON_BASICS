#Write a program to find out whether a student has passed or failed if it requires a
#total of 40% and at least 33% in each subject to pass. Assume 3 subjects and
#take marks as an input from the user.
name = input("Enter student name :")
print(name)

subject1 = int(input("Enter subject1 marks "))
subject2 = int(input("Enter subject2 marks "))
subject3 = int(input("Enter subject3 marks "))

total_percentage = (subject1 + subject2 + subject3)/ 300 * 100

if total_percentage >=40 and subject1>=33 and subject2>=33 and subject3>=33:
        print("You are pass" , total_percentage )

else:
        print("you fail" , total_percentage)
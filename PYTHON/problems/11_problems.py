#If the names of 2 friends are same; what will happen to the program in problem
#6?
#The program will overwrite the value of the first friend's name with the second friend's name, since dictionary keys must be unique
#

#If the program stores names in a dictionary or list without handling duplicates
#the second entry might replace the first one.

s = {}

name = input("Enter your name ")
lang = input ("Enter your language")
s.update({name : lang})

name = input("Enter your name ")
lang = input ("Enter your language")   ## second entry with same name will replace the first value 
s.update({name : lang})
 
print(s)
'''
6. Write a python function which converts inches to cms.
'''
def inch_to_cen(inch):
    if (inch == 0 ):
        return
    return inch * 2.54

n = int(input("Enter the inch: "))

print("Centimeter:", inch_to_cen(n))


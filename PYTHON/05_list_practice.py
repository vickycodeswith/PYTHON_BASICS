#Replace the double space from problem 3 with single spaces
lst = [10, 20, 30]

lst.append(40)
print(lst)        # [10, 20, 30, 40]

lst.insert(1, 15)
print(lst)        # [10, 15, 20, 30, 40]

lst.remove(20)
print(lst)        # [10, 15, 30, 40]

lst.pop()
print(lst)        # [10, 15, 30]

lst.sort()
print(lst)        # [10, 15, 30]
        
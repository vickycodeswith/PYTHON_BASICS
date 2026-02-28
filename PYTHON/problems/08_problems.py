# Can we have a set with 18 (int) and '18' (str) as a value in it?
# Yes, we can have both 18 (int) and '18' (str) as values in a set because they are of different data types. The integer 18 and the string '18' are considered distinct elements in a set, so they can coexist without any issues.
s = set()

s.add(18)
s.add("18")

print(s)



e = set()

s = { 12,2,3,3,3,4,4,5,6,7,8,8,9}

#sorted_list= sorted(s)
print(s) #sets can not reapet value 
    
a = {1, 2}
b = {1, 2, 3}

print(a.issubset(b))     
print(b.issuperset(a))   
print(a.isdisjoint({4,5}))  

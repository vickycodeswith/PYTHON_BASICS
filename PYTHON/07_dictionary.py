student = {"name": "Rahul", "age": 21, "course": "BCA"}

#keys methods
student = {"name": "Rahul", "age": 21}
print(student.keys())

#values methods
print(student.values())

#item methods
print(student.items())


#get methods
print(student.get("name"))

#update methods
student.update({"age": 22})
print(student)

#pop methods
student.pop("age")
print(student)

#popitem methods
student.popitem()
print(student)

#setDefault Methods
student = {"name": "Rahul"}
student.setdefault("age", 20)
print(student)




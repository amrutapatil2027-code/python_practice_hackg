student = {            
    "name": "amruta",
    "score":{
        "chem":98,
        "phy":97,
        "math":45,
    }
}
print(student.keys())
print(list(student.keys()))
print(len(list(student.keys())))
print(student.values())

print(student.items())  #returns all (key,value) pairs as tuples
pairs = list(student.items())
print(pairs[0])

print(student["name"])
print(student.get("name"))

# print(student["name2"])  #it will show error if we put wrong key
print(student.get("name2"))
 
new_dict = {"city":"delhi","age":16}
student.update(new_dict)
print(student)

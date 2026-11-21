# store following word meaning in a dictionary
#table = "apiece of furniture","list of facts and figures"
#cat = "a small animal"

dict = {
    "table":"a piece of furniture,list of facts and figure",
    "cat":"a small animal"
}

print(dict)

#you are given a list of subjects for students assume one classroom is required for 1 subject how many classrooms are needed by all students
#  python java c++ python javascript java python java c++ c

subjects = {
    "python","java","c++","python","javascript"," java","python", "java", "c++", "c"
}

print(len(subjects))


#wap to enter marks of 3 subjects from the user and store them in a dictionary . 
# start with an empty dictionary & add one by one use subjects name as key & marks as value

marks = {}

x = int(input("enter phy:"))
marks.update({"phy":x})

x = int(input("enter math:"))
marks.update({"math":x})

x = int(input("enter chem:"))
marks.update({"chem":x})

print(marks)


#figure out a way to store 9 & 9.0 as seperate value in the set.
#you can take help of built in data types

collection = set()

collection.add((9,float(9.0)))

print(collection)

values = {
    ("float",9.0),
    ("int",9)
}
print(values)
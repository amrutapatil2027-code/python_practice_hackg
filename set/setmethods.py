collection = set()

collection.add(1)
collection.add(2)
collection.add(2)
collection.add("amruta")
collection.add((1,2,3))
# collection.add([1,2,3])  can't add list bcz it is mutable

collection.remove(1)

print(collection)


collection = {"amruta","patil","yes"}
print(collection.pop())
print(collection.pop())

print(collection.clear())


set1 = {1,2,3}
set2 = {2,3,4}

print(set1.union(set2))
print(set1.intersection(set2))
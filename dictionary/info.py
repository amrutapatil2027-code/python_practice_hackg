# used to store data values in key:value pairs
# they are unordered mutable & don't allow duplicate keys

info = { 
    "key" : "value",
    "name" : "apna college",
    "learning" : "coading",
    12.39 : 23.45,
    "subjects":["python","c","java"]

}

print(info)
print(type(info))

print(info["name"])
print(info["subjects"])

info["name"] = "amruta"
print(info)

null_dict = {}
print(null_dict)

null_dict = {}
null_dict["name"]="amruta"
print(null_dict)

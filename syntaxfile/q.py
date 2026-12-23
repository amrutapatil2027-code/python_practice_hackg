with open("practice.txt","w") as f:
    f.write("hi everyone\nwe are learning file I/O\n using java\nilke programming in java.")


with open("practice.txt","r") as f:
    data=f.read()
new_data = data.replace("java","python")
print(new_data)





 
# word="learning"

# with open("practice.txt","r") as f:
#     data=f.read()
#     if(data.find(word)!=-1):
#         print("found")
#     else:
#         print("not found")






# def check_for_word():
#     word="learning"

#     with open("practice.txt","r") as f:
#         data=f.read()
#         if(data.find(word)!=-1):
#             print("found")
#         else:
#             print("not found")


# check_for_word()
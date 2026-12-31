#reading a file
# f=open('sample.txt','r') 
# data = f.read()
# print(data)

# f.close()

#writing a file

# f=open('myfile.txt','w')
# f.write('yes')
# f.close()

# with open('myfile.txt','a')as f:
#     f.write("hey i am inside")
    
# f=open('myfile.txt','r') 
# data = f.read()
# print(data)

with open ("myfile.txt","w") as f:
    f.write("hello")
with open ("myfile.txt","r") as f:
    print(f.read())
f=open("myfile.txt","r+")
f.write("amruta")
f=open("myfile.txt","r")
data=f.read()
print(data)

# f=open("myfile.txt","w+")
# f.write("yes")

# f=open("myfile.txt","a+")
# f.write("\namruta")
# f=open("myfile.txt","r")
# data=f.read()
# print(data)
f.close()


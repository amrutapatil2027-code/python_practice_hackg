# import os

# os.remove("dd.txt")


# from tkinter import * 
# root = Tk() 
# Label(root, text="Welcome to Python Programming").pack() 
# root.mainloop()


# word=input("enter word:")
# with open ("myfile.txt") as f:
#     words=f.read().split()

# if word in words:
#     print("word found")
# else:
#     print("not found")

with open ("myfile.txt","a") as f:
    f.write("pyn"+"\n")
with open ("myfile.txt","r") as f:
    print(f.read())
  
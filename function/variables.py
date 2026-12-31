# // 1.	Write a Python program to demonstrate local and global variables using functions.

x=3

def show_variable():
    y=22
    print("global variable:",x)
    print("local variable:",y)

def modify_variable():
    x=4
    print("modified variable:",x)

show_variable()
modify_variable()
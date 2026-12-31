#print the elements of the following list using a loop
#[1,4,9,16,25,36,49,64,81,100]
#search for a number x in this tuple using loop
#(1,4,9,16,25,36,49,64,81,100)

# num = [1,4,9,16,25,36,49,64,81,100]

# for i in num:
#     print(i)


# num = [1,4,9,16,25,36,49,64,81,100,36]

# x = 36

# idx = 0
# for el in num:
#     if(el==x):
#         print("nummber found at idx",idx)
#     idx+=1
 

#wap to find the sum of first n numbers.

# n = 5

# sum = 0
# for i in range(1,n+1):
#     sum += i

# print("total sum=",sum)




# 1.	Write a Python program to display the multiplication table of a given number using a for loop.

num=int(input("enter num:"))
for i in range(1,11):
    result=num*i

    print(result)


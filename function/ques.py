# #waf to print the length of a list.(list is the parameter)


# cities=["delhi","latur","udgir"]
# names = ["amruta","patl"]

# def print_len(list):
#     print(len(list)) 

# print_len(cities)
# print_len(names)






# 1.	Write a Python function to check whether a given number is even or odd.

# def check_even_odd(num):
#     if(num%2==0):
#         print("even")
#     else:
#         print("odd")

# check_even_odd(10)




# 1.	Write a Python program to calculate the factorial of a given number using a function.

# def fact(n):
#     if(n<0):
#         print("not valid")
#     else:
#         fact=1
#         for i in range(1,n+1):
#             fact=fact*i
#         print(fact)

# fact(-2)
# fact(3)


# 1.	Write a Python function to calculate the sum and average of three numbers.

# def sum(a,b,c):
#     sum=(a+b+c)
#     print(sum)

# sum(2,3,4)

# def avg(a,b,c):

#     avg=(a+b+c)/2
#     print(avg)

# avg(2,3,4)



# factorial


def fact(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    return fact

# n=int(input("enter a num:"))
print(fact(5))

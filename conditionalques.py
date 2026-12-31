#wap to check if a number entered by the user is odd or even

# num=int(input("enter a number:"))

# if(num%2==0):
#     print("even")
# else:
#     print("odd")


#wap to find the greatest of 3 numbers entered by the user

# a = int(input("enter first number:"))
# b = int(input("enter second number:"))
# c = int(input("enter third nummber:"))

# if(a>=b and a>=c):
#     print(a)
# elif(b>=c):
#     print(b)
# else:
#     print(c)


#wap to check if a nummber is a multiple of 7 or not

# num = int(input("enter a number:"))

# if(num%7==0):
#     print("multiple of 7")
# else:
#     print("not a multiple of 7")




# 1.	Write a Python program to find the largest of three numbers using if-elif-else statements.

# a=int(input("enter a number:"))
# b=int(input("enter a number:"))
# c=int(input("enter a number:"))

# if(a>b and a>c):
#     print("a is greater")

# elif(b>c):
#     print("b")

# else:
#     print(c)



# 1.	Write a Python program to calculate a student's grade based on marks using if-elif-else statements

marks=int(input("enter marks:"))
if(marks<=20):
    print("grade A")
elif(marks>20 and marks<50):
    print("grade B")
else:
    print("grade d")


    
year = int(input("Enter a year: ")) 
if (year % 4 == 0 and year % 100 != 0):
    print(year, "is a leap year") 
else:   
      print(year, "is not a leap year")
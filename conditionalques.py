#wap to check if a number entered by the user is odd or even

num=int(input("enter a number:"))

if(num%2==0):
    print("even")
else:
    print("odd")


#wap to find the greatest of 3 numbers entered by the user

a = int(input("enter first number:"))
b = int(input("enter second number:"))
c = int(input("enter third nummber:"))

if(a>=b and a>=c):
    print(a)
elif(b>=c):
    print(b)
else:
    print(c)


#wap to check if a nummber is a multiple of 7 or not

num = int(input("enter a number:"))

if(num%7==0):
    print("multiple of 7")
else:
    print("not a multiple of 7")
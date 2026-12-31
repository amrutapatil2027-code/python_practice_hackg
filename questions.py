#wap to input side of a square & print its area     
                                                  
# side = int(input("enter side:"))
# area = side*side
# print("area of a square:",area)

# 1.	Write a Python program to swap two numbers using a temporary variable and without using a temporary variable.

# a=9
# b=2
# print("before swapping:")
# print(a)
# print(b)
# temp=a
# a=b
# b=temp
# print("after swapping:")
# print(a)
# print(b)

# a=9
# b=2
# print("before swapping:")
# print(a)
# print(b)
# a,b=b,a
# print("after swapping:")
# print(a)
# print(b)


# p=20
# r=3
# t=3
# si=(p*r*t)/100
# print(si)
# print("total amount:",si+p)

s = input("Enter a sentence: ") 
word = input("Enter word: ")
print(s.find(word))
print("Count =", s.lower().split().count(word.lower()))
# 2.	Write a Python program to print numbers from 1 to 20, skipping multiples of 3 using the continue statement.

for i in range(1,21):
    if(i%3==0):
        continue
    else: 
        print(i)
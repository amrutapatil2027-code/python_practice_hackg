count = 1
while(count<=5):
    print("hello")
    count+=1

i = 1
while(i<=5):
    print(i)
    i+=1

i = 5
while(i>=1):
    print(i)
    i-=1

#print numbers from 1 to 100
i = 1
while(i<=100):
    print(i)
    i+=1

 #print numbers from 100 to 1


 #print the multiplication table of a number n
num = int(input("enter a number:"))
i = 1
while i<=10:
    print(num*i)
    i+=1

 #print elements of the following  list using a loop
#[1,4,9,16,25,36,49,64,81,100]
i = 1
while i <= 10:
    square = i*i
    print(square)
    i+=1

nums = [1,4,9,16,25,36,49,64,81,100]

idx = 0
while idx<len(nums):
    print(nums[idx])
    idx += 1

#search for a number x in this tuple using loop
#(1,4,9,16,25,36,49,64,81,100)

num = (1,4,9,16,25,36,49,64,81,100)

x=4

i=0
while i < len(num):
    if(num[i]==x):
        print("found at index",i)
    else:
        print("finding..")
    i+=1




N=int(input("enter a number:"))
sum=0
i=1
while i<=N:
    sum=sum+i
    i+=1
print(sum)
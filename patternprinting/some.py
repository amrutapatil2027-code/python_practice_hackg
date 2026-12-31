# *****
# n=5
# print('*'*n)




'''
*****
*****
*****
*****
*****
'''

# n=5
# for i in range(n):
#     for j in range(n):
#         print("*",end=" ")
#     print()






'''


*
**
***
****
*****
'''

# n=5
# for i in range(n):
#     for j in range(i+1):
#         print("*",end=" ")
#     print()



'''
*****
****
***
**
*
'''

# n=5
# for i in range(n):
#     for j in range(i,n):
#         print("*",end=" ")
#     print()


'''
     *
    **
   ***
  ****
 *****
'''

# n=5
# for i in range(n):
#     for j in range(i,n):
#         print(" ",end=" ")
#     for j in range(i+1):
#         print("*",end=" ")
#     print()



'''
*****
 ****
  ***
   **
    *
    '''

# n=5
# for i in range(n):
#     for j in range(i):
#         print(" ",end=" ")
#     for j in range(i,n):
#         print("*",end=" ")
#     print()



'''
     *
    ***
   *****
  *******
 *********
'''

# n=5

# for i in range(n):
#     for j in range(i,n):
#         print(" ",end=" ")
#     for j in range(i+1):
#         print("*",end=" ")
#     for j in range(i):
#         print("*",end=" ")
#     print()


'''
*********
 *******
  *****
   ***
    *
'''

# n=5
# for i in range(n):
#     for j in range(i):
#         print(" ",end=" ")
#     for j in range(i,n):
#         print("*",end=" ")
#     for j in range(i+1,n):
#         print("*",end=" ")
#     print()


'''
     0 1  2  3  4  5 6
0      *  *     *  * 
1    *       *       *     
2    *               *    2 6
3      *           *      3 5
4         *     *         4 4 
5            *            5 3

 '''


# for row in range(6):
#     for col in range(7):
#         if (row==0 and col%3!=0) or (row==1 and col%3==0) or (row-col==2) or (row+col==8):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()


        
    
''' 
****
****
****
****
'''

# for i in range(1,5):
#     for j in range(1,5):
#         print("*",end=" ")
#     print()

# for i in range(4):
#  print("* * * *")

n=4
for i in range(n):
    for j in range(i):
        print("*",end=" ")
    print()
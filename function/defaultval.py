
def cal_prod(a=2,b=1):
    print(a*b)
    return a*b

cal_prod()



def cal_prod(a,b=1):
    print(a*b)
    return a*b

cal_prod(2)



# def cal_prod(a=1,b):      will show error
#     print(a*b)            default val should be given from right side
#     return a*b

# cal_prod(2)
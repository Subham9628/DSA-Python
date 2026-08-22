import math
#brootfource approach
def gcd(num1,num2):
    if num1==0 or num2==0:return 0
    if num1<=num2:num=num1
    else:num=num2
    for i in range(num ,1,-1):
        if num1%i==0 and num2%i==0:
            return i
    return 1
print(gcd(20,12))

#ecludian algorithm
def gcd1(num1,num2):
    if num1==0 and num2==0:return 0
    while num2!=0:
        num1,num2=num2,num1%num2  # tuple assignment
    return abs(num1)
print(gcd1(12,20))


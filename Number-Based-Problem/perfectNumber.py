import math
def is_perfect(num):
    if num<=0: raise ValueError("Enter the Positive number")
    if num==1:return False
    total=1
    for i in range(2,int(num/2+1)):
        if num%i==0:
            print(i)
            total+=i
    return total==num
# print(is_perfect(12))


def is_perfect_best(num):
    if num<=0: raise ValueError("Enter the Positive number")
    if num==1:return False
    total=1
    limit=int(math.sqrt(num))
    for i in range(2,limit+1):
        if num%i==0:
            total+=i
            if(i!=num//i):
                total+=num//i
    return total==num
print(is_perfect_best(6))


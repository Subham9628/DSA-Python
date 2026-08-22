import math
num=int(input("Enter number :"))
count=0   

def is_prime(num):
    if num<=1: 
        return False
    if num==2:
        return True
    if num%2==0:
        return False
    limit=int (math.sqrt(num))+1;
    for i in range(3,limit,2):
        if num%i==0:
            return False;
    return True
if is_prime(num) :
    print(num ,"is prime Number")
else:
    print(num ," is not a prime Number")
for i in range(1,101):
    if is_prime(i):
        count+=1
print(count)

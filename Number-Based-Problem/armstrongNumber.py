num=int(input("Enter Number :"))

def is_armstrong(num):
    n=num; count=0; sum=0
    while n>0:
       count+=1
       n//=10
    n=num
    while n>0:
        value=n%10
        sum+=value**count
        n=n//10
    return num==sum
print(is_armstrong(num)) 



def factorial(num):
    
    if num==1 or num==0:return 1
    return num*factorial(num-1)

def is_strong(num):
    total=0
    temp=num
    while num!=0:
        value=factorial(num%10)
        total=total+value
        print(value)
        num=num//10
    return total==temp
print(is_strong(145))

    
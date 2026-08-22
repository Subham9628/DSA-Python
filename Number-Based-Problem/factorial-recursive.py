def factorial(num):
    if num<0:
        raise ValueError("factorial is  not define for negative numbers. ")
    if num==1 or num==0:return 1
    return num*factorial(num-1)
print(factorial(3))
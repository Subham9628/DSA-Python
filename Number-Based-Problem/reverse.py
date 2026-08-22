num=1001

def reverse(num):
    rev=num;sum=0
    while rev!=0:
        remains=rev%10
        sum=sum*10+remains
        rev//=10
    return sum
print(reverse(num))

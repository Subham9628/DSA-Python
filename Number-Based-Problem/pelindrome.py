num=3003


def is_pelindrome(num):
    if num<0:return False
    temp=num; reverse=0
    while temp!=0:
        reverse=reverse*10+temp%10
        temp//=10
    return reverse==num
print(is_pelindrome(num))


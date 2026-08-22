def fibonnaci(num):
    if num==0:return 1
    if num==1:return 2
    first=0
    seconed=1
    count=0
    list=[]
    while first<num:
        list.append(first)
        count+=1
        temp=first
        first=seconed
        seconed=seconed+temp
    return list
print("Fibonacci Series: ",fibonnaci(59))

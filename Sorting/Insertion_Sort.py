list=[4,2,6,3,5,3]

def insertion(list):
    n=len(list)
    for i in range(n):
        for j in range(i,0,-1):
            if(list[j]<list[j-1]):
                list[j],list[j-1]=list[j-1],list[j]
            else:break
insertion(list)
print(list)

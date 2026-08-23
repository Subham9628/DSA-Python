arr=[3,4,1,2,3,9,0]

def conquer(arr, left, right):
    n=0;l=0;r=0
    while(l<len(left)and r<len(right)):
        if(left[l]<right[r]):
            arr[n]=left[l];l+=1
        else:
            arr[n]=right[r];r+=1
        n+=1
    while(l<len(left)):
        arr[n]=left[l];n+=1;l+=1
    while(r<len(right)):
        arr[n]=right[r];n+=1;r+=1
        
def divide(arr):
    if(len(arr)==1):
        return
    mid=(len(arr))//2
    left=arr[0:mid]
    right=arr[mid:]
    divide(left)
    divide(right)
    conquer(arr,left, right)
    
divide(arr)
print(arr)
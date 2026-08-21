def meanOfArray(arr):
    total=0
    for i in arr:
        total+=i
    return total/len(arr)
list1=[3,4,6,2,3,5]
print((format(meanOfArray(list1),".2f")))

def meanOfArrayBest(arr):
    if not arr:raise ValueError("enter the value in array")
    return sum(arr)/len(arr)

print((format(meanOfArrayBest([]),".2f")))
